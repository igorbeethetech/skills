"""Renderiza o personagem de lado (ou de frente) e desenha os ossos REAIS por cima, uma cor por osso.
A imagem vira o primeiro quadro do vídeo de referência (Kling, Muse, Veo...). Só usa bpy e numpy.

  blender -b -P rig_reference.py -- modelo.glb --out ref.png [--view side|front] [--frame 1] [--action walk]
      [--frames 1-24] [--size 1024] [--keep-colors] [--map ossos.json]

--frames grava uma sequência (ref_0001.png...), útil para dar várias poses-chave ou testar a extração.
Sem --keep-colors o corpo sai em cinza (argila): a cor do osso não se confunde com roupa, pele ou madeira.
Grava também ref.json com a câmera e o mapa de ossos, lido por apply_poses.py."""
import argparse, json, math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from rig_common import BONES, argv, armature, bone_map, color, ends, facing, load_model
import bpy, numpy as np
from mathutils import Vector

p = argparse.ArgumentParser(); p.add_argument("model"); p.add_argument("--out", required=True)
p.add_argument("--view", choices=["side", "front"], default="side"); p.add_argument("--frame", type=int); p.add_argument("--frames")
p.add_argument("--action"); p.add_argument("--size", type=int, default=1024); p.add_argument("--keep-colors", action="store_true"); p.add_argument("--map")
a = p.parse_args(argv()); load_model(os.path.abspath(a.model)); sc = bpy.context.scene; arm = armature(); m = bone_map(arm, a.map)
if a.action:
    act = bpy.data.actions.get(a.action) or sys.exit(f"ação não encontrada; existem: {[x.name for x in bpy.data.actions]}")
    arm.animation_data_create(); arm.animation_data.action = act
    if getattr(act, "slots", None): arm.animation_data.action_slot = act.slots[0]
if a.frames: f0, f1 = map(int, a.frames.split("-")); frames = list(range(f0, f1 + 1))
else: frames = [a.frame if a.frame is not None else sc.frame_current]

# enquadramento fixo para toda a sequência: a câmera travada é o que permite comparar quadros
pts = []
meshes = [o for o in bpy.data.objects if o.type == "MESH" and (o.parent == arm or any(q.type == "ARMATURE" and q.object == arm for q in o.modifiers))]
for o in bpy.data.objects:
    if o.type == "MESH" and o not in meshes: o.hide_render = True          # formas de osso, chão e peças soltas ficam fora
for f in frames:
    sc.frame_set(f); dg = bpy.context.evaluated_depsgraph_get()
    for o in meshes:
        e = o.evaluated_get(dg); pts += [e.matrix_world @ Vector(c) for c in e.bound_box]
    for n in m: pts += ends(arm, m, n)
P = np.array([tuple(v) for v in pts]); lo, hi = P.min(0), P.max(0)
left, front, up = facing(arm, m)
# de lado: ele olha para a direita da imagem e o lado direito do corpo fica perto da câmera
if a.view == "side": right, back = front, -left
else: right, back = left, front
span = lambda v: np.ptp(P @ np.array(v)); mid = lambda v: float((P @ np.array(v)).max() + (P @ np.array(v)).min()) / 2
c = right * mid(right) + up * mid(up) + back * mid(back); wide = max(span(right), span(up)) * 1.25
cam = bpy.data.objects.new("RefCam", bpy.data.cameras.new("RefCam")); sc.collection.objects.link(cam); cam.data.type = "ORTHO"; cam.data.ortho_scale = wide
dist = float(np.linalg.norm(hi - lo)) * 3 + 1; pos = c + back * dist; cam.data.clip_end = dist * 3
from mathutils import Matrix
cam.matrix_world = Matrix.Translation(pos) @ Matrix((right, up, back)).transposed().to_4x4(); sc.camera = cam

if not a.keep_colors:
    clay = bpy.data.materials.new("Argila"); clay.use_nodes = True; bs = clay.node_tree.nodes["Principled BSDF"]
    bs.inputs["Base Color"].default_value = (.42, .42, .42, 1); bs.inputs["Roughness"].default_value = .9
    for o in meshes:
        o.data.materials.clear(); o.data.materials.append(clay)
w = bpy.data.worlds.new("W"); sc.world = w; w.use_nodes = True; w.node_tree.nodes["Background"].inputs[0].default_value = (.62, .64, .66, 1); w.node_tree.nodes["Background"].inputs[1].default_value = .8
sun = bpy.data.objects.new("Sol", bpy.data.lights.new("Sol", "SUN")); sun.data.energy = 2; sc.collection.objects.link(sun)
sun.rotation_euler = (back * -1 + up * -1.2 + right * -.6).to_track_quat("-Z", "Y").to_euler()
sc.render.engine = "CYCLES"; sc.cycles.device = "CPU"; sc.cycles.samples = 16; sc.cycles.use_denoising = False
sc.render.resolution_x = sc.render.resolution_y = a.size; sc.render.resolution_percentage = 100; sc.view_settings.view_transform = "Standard"; sc.render.image_settings.file_format = "PNG"

S = a.size
def pix(v): d = v - pos; return np.array([d.dot(right) / wide * S + S / 2, S / 2 - d.dot(up) / wide * S])
def capsule(img, A, B, r0, r1, rgb, alpha=1.0):
    x0, y0 = np.floor(np.minimum(A, B) - r0 - 2).astype(int).clip(0); x1, y1 = np.ceil(np.maximum(A, B) + r0 + 2).astype(int).clip(0, S)
    if x1 <= x0 or y1 <= y0: return
    Y, X = np.mgrid[y0:y1, x0:x1]; d = B - A; L2 = max(d @ d, 1e-6); t = np.clip(((X - A[0]) * d[0] + (Y - A[1]) * d[1]) / L2, 0, 1)
    dist_ = np.hypot(X - A[0] - t * d[0], Y - A[1] - t * d[1]); k = np.clip(r0 + (r1 - r0) * t - dist_ + .5, 0, 1)[..., None] * alpha
    img[y0:y1, x0:x1] = img[y0:y1, x0:x1] * (1 - k) + np.array(rgb) * k

base, ext = os.path.splitext(os.path.abspath(a.out)); os.makedirs(os.path.dirname(base), exist_ok=True)
for f in frames:
    sc.frame_set(f); out = f"{base}_{f:04d}.png" if a.frames else base + ".png"
    sc.render.filepath = out; bpy.ops.render.render(write_still=True)
    im = bpy.data.images.load(out); buf = np.empty(S * S * 4, np.float32); im.pixels.foreach_get(buf); rgb = buf.reshape(S, S, 4)[::-1, :, :3].copy()
    seg = [(n, pix(q[0]), pix(q[1]), (q[0] + q[1]).dot(back)) for n in m for q in [ends(arm, m, n)]]
    for n, A, B, _ in sorted(seg, key=lambda s: s[3]):      # o osso mais perto da câmera é desenhado por último
        capsule(rgb, A, B, S * .0085, S * .0045, color(n))
    o4 = np.ones((S, S, 4), np.float32); o4[..., :3] = rgb; im2 = bpy.data.images.new("o", S, S); im2.pixels.foreach_set(o4[::-1].ravel()); im2.filepath_raw = out; im2.file_format = "PNG"; im2.save()
    bpy.data.images.remove(im); bpy.data.images.remove(im2)
json.dump(dict(view=a.view, right=list(right), up=list(up), back=list(back), wide=wide, size=S, map=m), open(base + ".json", "w"), indent=1)
print("OK", len(frames), "imagem(ns);", len(m), "ossos;", base)
