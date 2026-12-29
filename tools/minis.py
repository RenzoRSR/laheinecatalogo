"""Crea las fotos livianas (fotos/mini/ID-N.webp) que usan las tarjetas y el buscador.
Correr desde la raíz del repo después de agregar o cambiar fotos: python3 tools/minis.py
Solo rehace las que faltan o cambiaron. Si una mini no existe, la web usa el .jpg original."""
import glob, os, re, hashlib, json
from PIL import Image
os.makedirs('fotos/mini', exist_ok=True)
idx = 'tools/minis.json'
old = json.load(open(idx)) if os.path.exists(idx) else {}
new = {}
for f in sorted(glob.glob('fotos/*.jpg')):
    n = os.path.basename(f)[:-4]
    if not re.search(r'-[12]$', n) or re.match(r'(portada|bloque|look|lifestyle)-', n): continue
    h = hashlib.md5(open(f, 'rb').read()).hexdigest(); new[n] = h
    out = f'fotos/mini/{n}.webp'
    if old.get(n) == h and os.path.exists(out): continue
    im = Image.open(f).convert('RGB'); im.thumbnail((600, 750), Image.LANCZOS)
    im.save(out, quality=80, method=6)
for f in glob.glob('fotos/mini/*.webp'):
    if os.path.basename(f)[:-5] not in new: os.remove(f)
json.dump(new, open(idx, 'w'), indent=0)
print(len(new), 'minis')
