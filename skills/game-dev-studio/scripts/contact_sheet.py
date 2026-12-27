"""Folha de contato para revisão: junta imagens com rótulo, na ordem do nome.

  python contact_sheet.py capturas/*.png --out folha.png [--cols 4] [--cell 480] [--pixel] [--title "Armas, câmera do jogo"]
  python contact_sheet.py --pairs antes/ depois/ --out comparacao.png

--pixel amplia sem suavizar (pixel art). --pairs casa os arquivos de mesmo nome das duas pastas, lado a lado."""
import argparse, glob, math, os
from PIL import Image, ImageDraw, ImageFont
p = argparse.ArgumentParser(); p.add_argument("images", nargs="*"); p.add_argument("--pairs", nargs=2); p.add_argument("--out", required=True); p.add_argument("--cols", type=int, default=4); p.add_argument("--cell", type=int, default=480)
p.add_argument("--pixel", action="store_true"); p.add_argument("--title", default=""); p.add_argument("--bg", default="#4b5560"); a = p.parse_args()
if a.pairs:
    names = sorted(set(os.listdir(a.pairs[0])) & set(os.listdir(a.pairs[1]))); items = [(os.path.join(d, n), f"{t}: {n}") for n in names if n.lower().endswith((".png", ".jpg", ".webp")) for d, t in zip(a.pairs, ("ANTES", "DEPOIS"))]; a.cols = 2 if a.cols == 4 else a.cols // 2 * 2
else: items = [(f, os.path.splitext(os.path.basename(f))[0]) for g in a.images for f in sorted(glob.glob(g))]
if not items: raise SystemExit("nenhuma imagem")
font = ImageFont.load_default(16); ims = []
for f, t in items:
    im = Image.open(f).convert("RGBA"); k = a.cell / max(im.size); k = max(1, int(k)) if a.pixel and k >= 1 else k
    ims.append((im.resize((max(1, round(im.width * k)), max(1, round(im.height * k))), Image.NEAREST if a.pixel else Image.LANCZOS), t))
H = max(i.height for i, _ in ims) + 28; top = 34 if a.title else 0; cols = min(a.cols, len(ims)); S = Image.new("RGB", (cols * (a.cell + 8) + 8, math.ceil(len(ims) / cols) * (H + 8) + 8 + top), a.bg); d = ImageDraw.Draw(S)
if a.title: d.text((10, 9), a.title, fill="white", font=font)
for q, (im, t) in enumerate(ims):
    x, y = 8 + q % cols * (a.cell + 8), 8 + top + q // cols * (H + 8); S.paste(im, (x + (a.cell - im.width) // 2, y), im)
    while d.textlength(t, font=font) > a.cell and len(t) > 4: t = t[:-2] + "…"
    d.text((x + 2, y + H - 24), t, fill="white", font=font)
S.save(a.out); print("OK", a.out, S.size, len(ims), "imagens")
