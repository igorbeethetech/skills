"""Dá a mesma pincelada a texturas de origens diferentes (filtro de Kuwahara), para o conjunto parecer de uma mão só.

  python painterly.py cor.png --out cor_pintada.png [--radius 4] [--passes 2] [--contrast 0.35] [--saturation 1.1]
      [--shadow "#2b2635"] [--protect mascara.png] [--detail 0.0]

--protect: branco guarda o original (olhos, boca, runas). --detail devolve um pouco do original em tudo (0 a 1).
Use na textura de COR. Em normal map, só com raio pequeno. Compare no jogo, na distância da câmera, antes de aplicar em lote."""
import argparse, cv2, numpy as np
p = argparse.ArgumentParser(); p.add_argument("image"); p.add_argument("--out", required=True); p.add_argument("--radius", type=int, default=4); p.add_argument("--passes", type=int, default=2)
p.add_argument("--contrast", type=float, default=.35); p.add_argument("--saturation", type=float, default=1.1); p.add_argument("--shadow", default="#2b2635"); p.add_argument("--protect"); p.add_argument("--detail", type=float, default=0)
a = p.parse_args(); im = cv2.imread(a.image, cv2.IMREAD_UNCHANGED)
if im is None: raise SystemExit("imagem não encontrada")
if im.ndim == 2: im = cv2.cvtColor(im, cv2.COLOR_GRAY2BGR)
alpha = im[..., 3] if im.shape[2] == 4 else None; src = im[..., :3].astype(np.float32) / (65535 if im.dtype == np.uint16 else 255); r = a.radius
lum = lambda x: x @ np.array([.11, .59, .30], np.float32)
def kuwahara(x):
    k = (r + 1, r + 1); g = lum(x); best = None
    for ay in (0, r):
        for ax in (0, r):                                          # quatro janelas; vence a mais uniforme, com peso suave
            f = lambda q: cv2.boxFilter(q, -1, k, anchor=(ax, ay), borderType=cv2.BORDER_REFLECT_101)
            m = f(x); v = np.maximum(f(g * g) - f(g) ** 2, 0); w = 1 / (1e-4 + v) ** 3
            best = [m * w[..., None], w] if best is None else [best[0] + m * w[..., None], best[1] + w]
    return best[0] / best[1][..., None]
out = src
for _ in range(a.passes): out = kuwahara(out)
g = lum(out); wide = cv2.GaussianBlur(g, (0, 0), max(4, max(g.shape) / 60)); out = out * (1 + a.contrast * np.clip((g - wide) / .15, -1, 1) * .5)[..., None]
g = lum(out)[..., None]; out = g + (out - g) * a.saturation
s = a.shadow.lstrip("#"); tint = np.array([int(s[i:i + 2], 16) / 255 for i in (4, 2, 0)], np.float32); d = np.clip(1 - g * 3.2, 0, 1) * .22; out = out * (1 - d) + tint * d   # sombra fria
keep = np.full(g.shape, a.detail, np.float32)
if a.protect: m = cv2.imread(a.protect, 0).astype(np.float32) / 255; keep = np.maximum(keep, cv2.resize(m, (g.shape[1], g.shape[0]))[..., None])
out = (np.clip(out * (1 - keep) + src * keep, 0, 1) * 255 + .5).astype(np.uint8)
if alpha is not None: out = np.dstack([out, (alpha // 257 if im.dtype == np.uint16 else alpha).astype(np.uint8)])
cv2.imwrite(a.out, out); print("OK", a.out, out.shape[1], "x", out.shape[0])
