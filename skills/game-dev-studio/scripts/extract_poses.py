"""Lê o vídeo de referência e devolve o ângulo de cada osso, quadro a quadro, pela cor desenhada por rig_reference.py.
EXPERIMENTAL: mede só o plano da imagem. Profundidade, giro do osso em torno do próprio eixo e dedos não saem daqui.

  python extract_poses.py video.mp4 --out poses.json [--overlay conferencia.mp4] [--start 0.5] [--end 3.5] [--min-conf 0.35] [--mirror-weak]

Aceita também uma pasta de PNGs (com --fps). Precisa de opencv-python e numpy.
Ângulo em graus: 0 = direita da imagem, 90 = para cima, da cabeça para a cauda do osso."""
import argparse, glob, json, os, sys
import cv2, numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from rig_common import BONES, color

p = argparse.ArgumentParser(); p.add_argument("video"); p.add_argument("--out", required=True); p.add_argument("--overlay"); p.add_argument("--fps", type=float)
p.add_argument("--start", type=float, default=0); p.add_argument("--end", type=float, default=1e9); p.add_argument("--min-conf", type=float, default=.35); p.add_argument("--smooth", type=int, default=3)
p.add_argument("--mirror-weak", action="store_true")
a = p.parse_args()

def frames():
    if os.path.isdir(a.video):
        for i, f in enumerate(sorted(glob.glob(os.path.join(a.video, "*.png")))): yield i / (a.fps or 24), cv2.imread(f)
        return
    c = cv2.VideoCapture(a.video); fps = c.get(cv2.CAP_PROP_FPS) or 24; i = 0
    while True:
        ok, im = c.read()
        if not ok: break
        t = i / fps; i += 1
        if a.start <= t <= a.end: yield t, im

fps = a.fps or (24 if os.path.isdir(a.video) else cv2.VideoCapture(a.video).get(cv2.CAP_PROP_FPS) or 24)
def segment(hsv, name):
    """Maior mancha da cor do osso -> duas pontas pelo eixo principal."""
    h0 = BONES[name][1] / 2; dh = np.abs(((hsv[..., 0].astype(np.int16) - h0) + 90) % 180 - 90)
    mask = ((dh <= 6) & (hsv[..., 1] > 140) & (hsv[..., 2] > 100)).astype(np.uint8)
    mask = cv2.morphologyEx(mask, cv2.MORPH_CLOSE, np.ones((5, 5), np.uint8)); n, lab, st, _ = cv2.connectedComponentsWithStats(mask)
    if n < 2: return None
    big = st[1:, cv2.CC_STAT_AREA].max(); keep = [i for i in range(1, n) if st[i, cv2.CC_STAT_AREA] >= max(12, big * .2)]   # osso cortado por outro que passa na frente
    if not keep: return None
    ys, xs = np.where(np.isin(lab, keep)); P = np.c_[xs, ys].astype(float); c = P.mean(0); w, v = np.linalg.eigh(np.cov((P - c).T) + np.eye(2) * 1e-6); d = v[:, 1]; t = (P - c) @ d
    return c + d * np.percentile(t, 1), c + d * np.percentile(t, 99), len(P), float(np.sqrt(w[1] / max(w[0], 1e-6)))

T, raw, imgs = [], [], []
for t, im in frames():
    hsv = cv2.cvtColor(im, cv2.COLOR_BGR2HSV); T.append(t); raw.append({n: segment(hsv, n) for n in BONES}); size = im.shape[:2]
    if a.overlay: imgs.append(im)
if not T: sys.exit("nenhum quadro lido")
N = len(T); out = {}; ends = [dict() for _ in range(N)]
for n, (par, _) in BONES.items():
    seen = [r[n] is not None for r in raw]
    if sum(seen) < N * .2: print(f"AVISO: {n} apareceu em {sum(seen)}/{N} quadros; ficou de fora"); continue
    L = np.array([np.linalg.norm(r[n][1] - r[n][0]) if r[n] else np.nan for r in raw]); ref = np.nanpercentile(L, 90)
    ang = np.full(N, np.nan); conf = np.zeros(N)
    # Qual ponta é a cabeça? Cada quadro vota (perto do pai, longe do filho) e o caminho mais contínuo do clipe inteiro
    # decide (Viterbi com dois estados), porque num quadro com o osso tapado o voto isolado erra.
    idx = [i for i in range(N) if seen[i]]; dist = lambda u, v: float(np.linalg.norm(u - v)); vote = []
    for i in idx:
        A, B = raw[i][n][:2]; c = 0.0                                                # > 0: trocar as pontas
        if par and par in ends[i]: c += dist(A, ends[i][par][1]) - dist(B, ends[i][par][1])
        elif n == "spine": c += B[1] - A[1]
        elif n.startswith("thigh"): c += dist(A, ends[i]["spine"][0]) - dist(B, ends[i]["spine"][0]) if "spine" in ends[i] else A[1] - B[1]
        kid = next((raw[i][k] for k, (q, _) in BONES.items() if q == n and n != "spine" and raw[i][k]), None)
        if kid: c += min(dist(B, kid[0]), dist(B, kid[1])) - min(dist(A, kid[0]), dist(A, kid[1]))
        vote.append(c / ref * min(1, L[i] / ref) ** 2)
    U = [(raw[i][n][1] - raw[i][n][0]) / max(L[i], 1) for i in idx]; cost = np.array([0, 0.0]); back = []
    for k in range(len(idx)):
        if k:
            turn = float(U[k] @ U[k - 1]) * 2 / (idx[k] - idx[k - 1]); T2 = np.array([[1 - turn, 1 + turn], [1 + turn, 1 - turn]]); tot = cost[:, None] + T2; back.append(tot.argmin(0)); cost = tot.min(0)
        cost = cost + np.array([vote[k], -vote[k]])
    st = [int(cost.argmin())]
    for bk in reversed(back): st.append(int(bk[st[-1]]))
    for i, sw in zip(idx, reversed(st)):
        A, B, area, elong = raw[i][n]
        if sw: A, B = B, A
        ends[i][n] = (A, B); ang[i] = np.degrees(np.arctan2(A[1] - B[1], B[0] - A[0])); conf[i] = min(1, L[i] / ref) * min(1, elong / 3)
    # A cabeça do osso fica a uma distância quase fixa da cauda do pai. Longe disso, é pedaço de osso tapado: não vale.
    if par:
        off = np.array([ends[i][n][0] - ends[i][par][1] if n in ends[i] and par in ends[i] else [np.nan, np.nan] for i in range(N)])
        if np.isfinite(off).any(): dev = np.linalg.norm(off - np.nanmedian(off, 0), axis=1); conf *= np.where(np.isfinite(dev), np.exp(-(dev / (.3 * ref)) ** 2), .5)
    ok = conf >= a.min_conf
    if ok.sum() < 2: print(f"AVISO: {n} sem quadros confiáveis"); continue
    u = np.degrees(np.unwrap(np.radians(ang[ok]))); full = np.interp(np.arange(N), np.where(ok)[0], u)          # buraco vira interpolação e fica marcado em conf
    if a.smooth > 1: k = a.smooth; full = np.convolve(np.pad(full, k // 2, "edge"), np.ones(k) / k, "valid")[:N]
    out[n] = dict(angle=[round(float(x), 2) for x in full], conf=[round(float(x), 2) for x in conf], interpolated=int(N - ok.sum()))

# ciclo: o par de quadros com pose mais parecida e pelo menos 0,3 s entre eles
weak = [n for n in out if out[n]["interpolated"] > .35 * N]; use = [n for n in out if n not in weak and not n.startswith(("spine", "head"))]
M = np.array([out[n]["angle"] for n in use]).T if len(use) > 2 else None; loop = None
if M is not None and N > fps * .5:
    best = (1e9, 0, 0); vel = np.gradient(M, axis=0)
    for i in range(N):
        for j in range(i + int(fps * .3), N):
            d = np.abs((M[i] - M[j] + 180) % 360 - 180).mean() + .5 * np.abs(vel[i] - vel[j]).mean()
            if d < best[0] - .15: best = (d, i, j)
    loop = dict(start=best[1], end=best[2], seconds=round((best[2] - best[1]) / fps, 3), mean_diff_deg=round(float(best[0]), 2))
# membro quase sempre tapado (o braço de trás): em ciclo simétrico, copia o do outro lado com meio ciclo de atraso
if a.mirror_weak and loop:
    s0, T0 = loop["start"], loop["end"] - loop["start"]
    for n in weak:
        o = n[:-1] + ("R" if n.endswith("L") else "L")
        if n[-2:] in (".L", ".R") and o in out and o not in weak:
            v = out[o]["angle"]; out[n]["angle"] = [v[s0 + (i - s0 + T0 // 2) % T0] for i in range(N)]; out[n]["mirrored"] = True; print(f"{n}: copiado de {o} com meio ciclo de atraso")
weak = [n for n in weak if not out[n].get("mirrored")]
json.dump(dict(fps=fps, frames=N, size=[size[1], size[0]], bones=out, loop=loop), open(a.out, "w"), indent=1)
bad = {n: b["interpolated"] for n, b in out.items() if b["interpolated"]}
if weak: print("POUCO CONFIÁVEL (mais de 35% dos quadros sem leitura):", ", ".join(weak), "- em andar ou correr, use --mirror-weak; em golpe, outra referência ou ajuste à mão")
print(f"OK {N} quadros, {len(out)}/{len(BONES)} ossos; ciclo sugerido: {loop}; quadros interpolados: {bad or 'nenhum'}")
if a.overlay:
    w = cv2.VideoWriter(a.overlay, cv2.VideoWriter_fourcc(*"mp4v"), fps, (size[1], size[0]))
    for i, im in enumerate(imgs):
        for n, (A, B) in ends[i].items():
            cv2.line(im, tuple(int(x) for x in A), tuple(int(x) for x in B), (255, 255, 255), 2, cv2.LINE_AA); cv2.circle(im, tuple(int(x) for x in A), 5, (0, 0, 0), -1, cv2.LINE_AA)
        w.write(im)
    w.release()
