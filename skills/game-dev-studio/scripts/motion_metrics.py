"""Mede os clipes de um GLB sem abrir engine nem Blender. Só precisa de numpy.

  python motion_metrics.py personagem.glb [--clip walk] [--fps 60] [--jump 28] [--speed 1.4] [--up y] [--json saida.json]

SALTO  maior giro de um osso entre dois quadros (graus). Alto = estalo visível. O limite de 28 a 60 fps é um ponto de partida.
LOOP   diferença de pose entre o começo e o fim (graus). Só importa em clipe que repete.
PÉ     em clipe no lugar, o pé de apoio deve recuar em velocidade constante. Mostra a velocidade média e o quanto ela
       varia (escorregão). Com --speed, compara com a velocidade real do personagem no jogo, em m/s."""
import argparse, json, struct, sys
import numpy as np

p = argparse.ArgumentParser(); p.add_argument("glb"); p.add_argument("--clip"); p.add_argument("--fps", type=float, default=60); p.add_argument("--jump", type=float, default=28)
p.add_argument("--speed", type=float); p.add_argument("--up", choices="yz", default="y"); p.add_argument("--json"); a = p.parse_args()
raw = open(a.glb, "rb").read()
if raw[:4] != b"glTF": sys.exit("não é um GLB")
n = struct.unpack("<I", raw[12:16])[0]; J = json.loads(raw[20:20 + n]); BIN = raw[20 + n + 8:]
if "EXT_meshopt_compression" in J.get("extensionsRequired", []) + J.get("extensionsUsed", []):
    sys.exit("GLB comprimido com meshopt (comum em geradores). Abra no Blender e exporte de novo sem compressão, ou: npx @gltf-transform/cli copy entrada.glb saida.glb")
CT = {5120: "i1", 5121: "u1", 5122: "<i2", 5123: "<u2", 5125: "<u4", 5126: "<f4"}; NC = {"SCALAR": 1, "VEC3": 3, "VEC4": 4}
def acc(i):
    A = J["accessors"][i]; V = J["bufferViews"][A["bufferView"]]; t = np.dtype(CT[A["componentType"]]); k = NC[A["type"]]; o = V.get("byteOffset", 0) + A.get("byteOffset", 0); st = V.get("byteStride", t.itemsize * k)
    r = np.array([np.frombuffer(BIN, t, k, o + st * q) for q in range(A["count"])], float)
    if A.get("normalized"): r /= np.iinfo(t).max
    return r
def qm(q): x, y, z, w = q; return np.array([[1-2*(y*y+z*z), 2*(x*y-z*w), 2*(x*z+y*w)], [2*(x*y+z*w), 1-2*(x*x+z*z), 2*(y*z-x*w)], [2*(x*z-y*w), 2*(y*z+x*w), 1-2*(x*x+y*y)]])
def interp(T, V, t, rot, step):
    i = int(np.clip(np.searchsorted(T, t, "right") - 1, 0, len(T) - 1)); j = min(i + 1, len(T) - 1)
    if i == j or step: return V[i]
    f = np.clip((t - T[i]) / (T[j] - T[i]), 0, 1); A, B = V[i], V[j]
    if rot:
        d = A @ B
        if d < 0: B, d = -B, -d
        if d < .9995: th = np.arccos(d); return (np.sin((1 - f) * th) * A + np.sin(f * th) * B) / np.sin(th)
    r = A + (B - A) * f; return r / np.linalg.norm(r) if rot else r

N = J["nodes"]; parent = {c: i for i, q in enumerate(N) for c in q.get("children", [])}; joints = {j for s in J.get("skins", []) for j in s["joints"]} or set(range(len(N)))
name = lambda i: N[i].get("name", str(i)); up = 1 if a.up == "y" else 2; ground = [0, 2] if up == 1 else [0, 1]
def order():
    out = []; st = [i for i in range(len(N)) if i not in parent]
    while st: i = st.pop(); out.append(i); st += N[i].get("children", [])
    return out
ORD = order(); feet = [i for i in joints if any(k in name(i).lower() for k in ("foot", "toe", "pe.", "ball"))]
low = [i for i in feet if "toe" in name(i).lower() or "ball" in name(i).lower()] or feet; res = {}; bad = False
for an in J.get("animations", []):
    nm = an.get("name", "?")
    if a.clip and nm != a.clip: continue
    ch = {}
    for c in an["channels"]:
        s = an["samplers"][c["sampler"]]; v = acc(s["output"])
        if s.get("interpolation") == "CUBICSPLINE": v = v[1::3]
        if c["target"]["path"] in ("rotation", "translation"): ch[(c["target"]["node"], c["target"]["path"])] = (acc(s["input"])[:, 0], v, s.get("interpolation") == "STEP")
    if not ch: continue
    t0 = min(c[0][0] for c in ch.values()); end = max(c[0][-1] for c in ch.values()); ts = np.arange(t0, end + 1e-6, 1 / a.fps); Q = {}; P = {i: [] for i in low}
    for t in ts:
        W = {}
        for i in ORD:
            q = N[i]; r = np.array(q.get("rotation", [0, 0, 0, 1]), float); tr = np.array(q.get("translation", [0, 0, 0]), float); sc = np.array(q.get("scale", [1, 1, 1]), float)
            if (i, "rotation") in ch: r = interp(*ch[(i, "rotation")][:2], t, True, ch[(i, "rotation")][2])
            if (i, "translation") in ch: tr = interp(*ch[(i, "translation")][:2], t, False, ch[(i, "translation")][2])
            M = np.eye(4)
            if "matrix" in q: M = np.array(q["matrix"]).reshape(4, 4).T
            else: M[:3, :3] = qm(r) * sc; M[:3, 3] = tr
            W[i] = W[parent[i]] @ M if i in parent else M
            if i in joints: Q.setdefault(i, []).append(r)
            if i in P: P[i].append(W[i][:3, 3])
    ang = lambda x, y: np.degrees(2 * np.arccos(np.clip(np.abs((x * y).sum(-1)), 0, 1)))
    jump = (0, "", 0)
    for i, q in Q.items():
        q = np.array(q)
        if len(q) > 1: d = ang(q[1:], q[:-1]); k = int(d.argmax()); jump = max(jump, (float(d[k]), name(i), float(ts[k + 1])))
    loop = max((float(ang(np.array(q)[0], np.array(q)[-1])), name(i)) for i, q in Q.items()); slide = {}
    for i, q in P.items():
        q = np.array(q)
        if len(q) < 4: continue
        h = q[:, up]; v = np.diff(q[:, ground], axis=0) * a.fps; on = (h[1:] < h.min() + .12 * max(np.ptp(h), .02)) & (np.abs(np.diff(h)) * a.fps < .35)
        if on.sum() < 3: continue
        m = v[on].mean(0); s = dict(velocidade=round(float(np.linalg.norm(m)), 3), variacao=round(float(np.linalg.norm(v[on] - m, axis=1).mean()), 3), quadros=int(on.sum()))
        if a.speed is not None: s["escorrega"] = round(abs(s["velocidade"] - a.speed), 3)
        slide[name(i)] = s
    alert = jump[0] > a.jump; bad |= alert
    res[nm] = dict(segundos=round(float(end - t0), 3), salto=dict(graus=round(jump[0], 1), osso=jump[1], tempo=round(jump[2], 3), alerta=alert), loop=dict(graus=round(loop[0], 1), osso=loop[1]), pe=slide)
    print(f"{nm}: {end - t0:.2f}s | SALTO {jump[0]:.1f}° em {jump[1]} aos {jump[2]:.2f}s{'  <-- ACIMA DE %g°' % a.jump if alert else ''} | LOOP {loop[0]:.1f}° em {loop[1]}")
    for k, s in slide.items(): print(f"   PÉ {k}: apoio a {s['velocidade']} m/s, varia {s['variacao']} m/s" + (f", escorrega {s['escorrega']} m/s" if a.speed is not None else ""))
if not res: sys.exit("nenhum clipe encontrado; existem: " + ", ".join(x.get("name", "?") for x in J.get("animations", [])))
if a.json: json.dump(res, open(a.json, "w"), indent=1, ensure_ascii=False)
sys.exit(1 if bad else 0)
