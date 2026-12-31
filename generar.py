import sys, time, json, random, re
import numpy as np, torch, soundfile as sf
sys.path.insert(0, 'codigo/chatterbox/src')
from chatterbox.tts import ChatterboxTTS
from texto import pieces
import chatterbox.models.t3.t3 as t3mod
def free():
    if torch.backends.mps.is_available(): torch.mps.empty_cache()
def steps(it, **_):
    # La memoria del chip gráfico crece con cada paso si no se libera.
    for i in it:
        if i % 10 == 0: free()
        yield i
t3mod.tqdm = steps
ref, *jobs = sys.argv[1:]  # después: lectura.json salida.wav, las veces que haga falta
dev = 'mps' if torch.backends.mps.is_available() else 'cpu'
t0 = time.time(); m = ChatterboxTTS.from_local('modelo', dev); print('cargado en', dev, round(time.time() - t0), 's', flush=True)
if ref != '-': m.prepare_conditionals(ref, exaggeration=0.45)  # '-' usa la voz que trae Chatterbox
sr = m.sr; gap = lambda s: np.zeros(int(sr * s), dtype=np.float32)
def trim(a):
    f = sr // 50; e = np.array([np.sqrt((a[i:i+f]**2).mean()) for i in range(0, len(a) - f, f)]); k = np.where(e > e.max() * .02)[0]
    return a[max(0, k[0]-2)*f:(k[-1]+4)*f]
for src, out in zip(jobs[::2], jobs[1::2]):
    t0 = time.time(); audio = []; log = []
    for p, point in enumerate(json.load(open(src))):
        for text in pieces(point):
            best = None
            for seed in (7, 21, 42):
                random.seed(seed); np.random.seed(seed); torch.manual_seed(seed)
                t = time.time(); a = trim(m.generate(text, language_id='es', exaggeration=.45, cfg_weight=.5, temperature=.7).squeeze(0).numpy().astype(np.float32))
                rate = len(text) / (len(a) / sr); free(); print(f'punto {p+1} semilla {seed}: {len(a)/sr:.1f}s audio en {time.time()-t:.0f}s, {rate:.1f} letras/s | {text}', flush=True)
                if best is None or abs(rate - 15) < abs(best[0] - 15): best = (rate, a)
                if 11 <= rate <= 20: break  # fuera de eso suele haber palabras perdidas o de más
            audio += [best[1], gap(.35)]
        audio.append(gap(.6))
    a = np.concatenate(audio); a = a / np.abs(a).max() * .9
    sf.write(out, a, sr); d = time.time() - t0
    print(f'TOTAL {len(a)/sr:.0f}s de audio en {d:.0f}s ({d/(len(a)/sr):.2f}x)')
