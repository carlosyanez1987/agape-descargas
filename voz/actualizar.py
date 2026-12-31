"""Deja en una carpeta los audios de las lecturas de la lista: graba las que faltan y borra las que salieron.

Uso: actualizar.py lista.json carpeta [máximo de grabaciones]
Voz: Kokoro, Alex, de corrido y pausada, como la eligió Carlos. Necesita la carpeta `kokoro` al lado.
"""
import json, os, re, shutil, subprocess, sys, tempfile, time
import numpy as np, torch, soundfile as sf
from kokoro import KModel, KPipeline
from texto import fingerprint, pieces

SR, SPEED, STYLE, LIMIT, BETWEEN_POINTS = 24000, .88, 150, 480, .6
lista, folder, *most = sys.argv[1:]
most = int(most[0]) if most else 10 ** 6
os.makedirs(folder, exist_ok=True)
index_path = f'{folder}/audios.json'
index = json.load(open(index_path)) if os.path.exists(index_path) else {}

model = KModel(repo_id='hexgrad/Kokoro-82M', config='kokoro/config.json', model='kokoro/kokoro-v1_0.pth').eval()
pipe = KPipeline(lang_code='e', repo_id='hexgrad/Kokoro-82M', model=False)
style = torch.load('kokoro/em_alex.pt', weights_only=True)[STYLE]


def sounds(t):
    r = pipe.g2p(t)
    return (r[0] if isinstance(r, tuple) else r).replace('θ', 's')  # «s» en lugar de la «z» de España


def blocks(point):
    """Trozos lo más largos posible: Kokoro admite 510 sonidos, y de corrido la voz no salta."""
    out = []
    for s in [s for x in pieces(point) for s in re.split(r'(?<=[.!?])\s+', x) if s]:
        if out and len(sounds(out[-1] + ' ' + s)) < LIMIT: out[-1] += ' ' + s
        else: out.append(s)
    return out


def encode(wav, out):
    if shutil.which('ffmpeg'): cmd = ['ffmpeg', '-y', '-loglevel', 'error', '-i', wav, '-c:a', 'aac', '-b:a', '48k', '-movflags', '+faststart', '-f', 'mp4', out]
    else: cmd = ['afconvert', '-f', 'm4af', '-d', 'aac', '-b', '48000', wav, out]
    subprocess.run(cmd, check=True)


def record(day, out):
    audio, starts, at = [], [], 0
    for point in day['points']:
        starts.append(round(at / SR, 2))
        for b in blocks(point):
            ps = sounds(b)
            if not 0 < len(ps) <= 510: raise ValueError(f'trozo de {len(ps)} sonidos: {b[:60]}')
            audio.append(model(ps, style, SPEED).numpy()); at += len(audio[-1])
        audio.append(np.zeros(int(SR * BETWEEN_POINTS), dtype=np.float32)); at += len(audio[-1])
    a = np.concatenate(audio)
    with tempfile.TemporaryDirectory() as tmp:
        sf.write(f'{tmp}/a.wav', a / np.abs(a).max() * .9, SR)
        encode(f'{tmp}/a.wav', f'{tmp}/a.m4a')
        shutil.move(f'{tmp}/a.m4a', out)
    return starts, len(a) / SR


days = json.load(open(lista))
if not days: sys.exit('La lista llegó vacía: no se toca nada.')
kept, made, failed = {}, 0, []
for day in days:
    key, said = str(day['id']), fingerprint(day['points'])
    name = f"{key}-{day['chars']}-{said}.m4a"  # otro texto, otro nombre: el teléfono baja el corregido
    old = index.get(key)
    if old and old.get('said') == said and os.path.exists(f"{folder}/{old['file']}"):
        kept[key] = old
        continue
    if made >= most: continue
    t0 = time.time()
    try:
        starts, seconds = record(day, f'{folder}/{name}')
    except Exception as e:  # una lectura con problemas no frena a las demás: la lee la voz del teléfono
        failed.append(key); print(f"FALLÓ {day['date'][:10]} {key}: {e}", flush=True)
        continue
    made += 1
    kept[key] = {'file': name, 'starts': starts, 'chars': day['chars'], 'said': said}
    json.dump({**index, **kept}, open(index_path, 'w'))  # si se corta, sigue desde aquí
    print(f"{day['date'][:10]} {key}: {seconds:.0f}s en {time.time() - t0:.0f}s", flush=True)

json.dump(kept, open(index_path, 'w'))
files = {r['file'] for r in kept.values()}
gone = [f for f in os.listdir(folder) if f.endswith('.m4a') and f not in files]
for f in gone: os.remove(f'{folder}/{f}')
print(f'LISTO: {len(kept)} con audio, {made} nuevas, {len(gone)} borradas, {len(failed)} fallidas')
