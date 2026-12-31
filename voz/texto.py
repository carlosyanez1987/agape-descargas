"""Prepara el texto de una lectura para la voz: números y citas en palabras, en trozos cortos."""
import hashlib, re

U = 'cero uno dos tres cuatro cinco seis siete ocho nueve diez once doce trece catorce quince dieciséis diecisiete dieciocho diecinueve veinte veintiuno veintidós veintitrés veinticuatro veinticinco veintiséis veintisiete veintiocho veintinueve'.split()
D = {3: 'treinta', 4: 'cuarenta', 5: 'cincuenta', 6: 'sesenta', 7: 'setenta', 8: 'ochenta', 9: 'noventa'}
C = {1: 'ciento', 2: 'doscientos', 3: 'trescientos', 4: 'cuatrocientos', 5: 'quinientos', 6: 'seiscientos', 7: 'setecientos', 8: 'ochocientos', 9: 'novecientos'}


# Libros abreviados: solo se expanden si después viene el capítulo.
BOOKS = {
    'Jn': 'Juan', 'Jaun': 'Juan', 'Ef': 'Efesios', 'Co': 'Corintios', 'He': 'Hebreos', 'Heb': 'Hebreos', 'Hb': 'Hebreos',
    'Col': 'Colosenses', 'Cl': 'Colosenses', 'Ro': 'Romanos', 'Rm': 'Romanos', 'Rom': 'Romanos', 'Ap': 'Apocalipsis',
    'Mt': 'Mateo', 'Mr': 'Marcos', 'Mc': 'Marcos', 'Lc': 'Lucas', 'Ti': 'Timoteo', 'Tim': 'Timoteo', 'Gn': 'Génesis',
    'Zac': 'Zacarías', 'Dt': 'Deuteronomio', 'P': 'Pedro', 'Pe': 'Pedro', 'Ts': 'Tesalonicenses', 'Sal': 'Salmo',
    'Nm': 'Números', 'Fil': 'Filipenses', 'Gá': 'Gálatas', 'Hch': 'Hechos', 'Jer': 'Jeremías', 'Is': 'Isaías',
    'Ex': 'Éxodo', 'Éx': 'Éxodo', 'Exodo': 'Éxodo', 'Ez': 'Ezequiel', 'Lv': 'Levítico', 'R': 'Reyes', 'S': 'Samuel', 'Cr': 'Crónicas', 'Stg': 'Santiago', 'Flp': 'Filipenses', 'Pr': 'Proverbios', 'Jos': 'Josué', 'Os': 'Oseas', 'Mal': 'Malaquías', 'Dn': 'Daniel', 'Jl': 'Joel', 'Tit': 'Tito', 'Ec': 'Eclesiastés', 'Flm': 'Filemón',
}
NUMBERED = 'Juan|Pedro|Corintios|Timoteo|Tesalonicenses|Reyes|Samuel|Crónicas'
CENTURIES = {'XII': 'doce', 'XVIII': 'dieciocho', 'XIX': 'diecinueve', 'XX': 'veinte', 'XXI': 'veintiuno'}


# Palabra en mayúsculas que se puede leer: «YO SOY», «SEÑOR». La voz la deletrea si cree que es una sigla.
READABLE = re.compile(r'\b(?![IVXLCDM]+\b)(?=\w\w)(?:(?:[BCDFGPT][RL]|CH|LL|RR|QU|[BCDFGHJKLMNÑPQRSTVWXYZ])?[AEIOUÁÉÍÓÚÜ]{1,3}[NSRLDZYMX]?)+\b')


def words(n):
    if n < 30: return U[n]
    if n < 100: return D[n // 10] + (f' y {U[n % 10]}' if n % 10 else '')
    if n == 100: return 'cien'
    if n < 1000: return C[n // 100] + (f' {words(n % 100)}' if n % 100 else '')
    if n < 1000000:
        k = n // 1000
        return ('mil' if k == 1 else f'{words(k)} mil') + (f' {words(n % 1000)}' if n % 1000 else '')
    return str(n)


def spoken(text):
    t = re.sub(r'^\d+\.\s*', '', text)  # el número del punto no se lee
    t = re.sub(r'\bp(?:ág)?\.\s*(?=\d)', 'página ', t)
    t = re.sub(r'\b(' + '|'.join(sorted(BOOKS, key=len, reverse=True)) + r')\.? ?(?=\d+\s?[:.,;)-]|\d+$)', lambda m: BOOKS[m[1]] + ' ', t)
    t = re.sub(r'\b(Juan|Mateo|Tito|Pedro|Job|Salmo)\. (?=\d+:)', r'\1 ', t)
    t = re.sub(r'(?<![\d:,-])\b([123]) ?(?=(?:' + NUMBERED + r')\b)', lambda m: {'1': 'Primera', '2': 'Segunda', '3': 'Tercera'}[m[1]] + ' de ', t)
    t = re.sub(r'\b(' + '|'.join(CENTURIES) + r')\b', lambda m: CENTURIES[m[1]], t)
    t = READABLE.sub(lambda m: m[0].lower(), t)
    t = re.sub(r'\b[Ss]em\.\s*(?=\d)', 'semana ', t)
    t = re.sub(r'\b[Vv]s?\.\s*(?=\d)', 'versículo ', t)
    t = re.sub(r'\b[Pp]ágs?\.?\s*(?=\d)', 'página ', t).replace('%', ' por ciento').replace('[…]', '').replace('[', '').replace(']', '')
    t = re.sub(r'(\d[abc]?);\s*(?=\d+:)', r'\1, y ', t)  # otro capítulo del mismo libro: no queda suelto
    t = re.sub(r'(\d):(?=\d)', r'\1, ', t)
    t = re.sub(r'(\d[a-c]?)[-–](?=\d)', r'\1 al ', t)
    t = re.sub(r'(\d)([abc])\b', r'\1 \2', t)  # «22a» se lee «veintidós a»
    t = re.sub(r'\d+', lambda m: words(int(m[0])), t)
    t = re.sub(r'([.!?”])?\s*\(([^)]*)\)\.?', lambda m: ('' if m[1] in (None, '”') else m[1]) .join(['”' if m[1] == '”' else '', '']) + (' ' if m[1] in ('.', '!', '?') else '. ') + m[2][:1].upper() + m[2][1:] + '.', t)
    return re.sub(r'\.(\s*\.)+', '.', re.sub(r'\s+', ' ', t.replace(';', '.').replace('“', '').replace('”', ''))).strip()


def pieces(text, limit=240):
    out = []
    for s in re.split(r'(?<=[.!?])\s+', spoken(text)):
        # Una frase muy larga se corta en la coma más cercana a la mitad.
        parts = [s]
        while len(parts[-1]) > 290:
            s = parts.pop()
            cuts = [m.end() for m in re.finditer(r'[,:]\s', s)] or [m.end() for m in re.finditer(r'\s', s)]
            k = min(cuts, key=lambda c: abs(c - min(len(s) / 2, 240)))
            parts += [s[:k].strip(), s[k:].strip()]
        for x in parts:
            if out and len(out[-1]) + len(x) < limit and len(parts) == 1: out[-1] += ' ' + x
            elif x: out.append(x)
    return out


def fingerprint(points):
    """Cambia si cambia lo que se le da a la voz: porque corrigieron la lectura o porque se corrigió este archivo."""
    return hashlib.sha1('|'.join(map(spoken, points)).encode()).hexdigest()[:8]


def missing(days, index):
    """Las lecturas de la lista que no tienen audio o lo tienen con otro texto."""
    return [d for d in days if index.get(str(d['id']), {}).get('said') != fingerprint(d['points'])]
