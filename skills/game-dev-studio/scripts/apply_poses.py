"""Aplica os ângulos de extract_poses.py nos ossos do modelo e exporta um GLB com o clipe pronto para revisão.
A profundidade (o quanto o osso sai do plano) vem da pose de descanso; ajuste depois olhando de frente.

  blender -b -P apply_poses.py -- modelo.glb poses.json --ref ref.json --out andar.glb --name walk
      [--loop] [--fps 30] [--start 12 --end 36]

--loop usa o ciclo sugerido em poses.json (ou --start/--end) e distribui a diferença para o fim casar com o começo."""
import argparse, json, math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from rig_common import BONES, argv, armature, ends, load_model
import bpy
from mathutils import Matrix, Vector

p = argparse.ArgumentParser(); p.add_argument("model"); p.add_argument("poses"); p.add_argument("--ref", required=True); p.add_argument("--out", required=True); p.add_argument("--name", default="clip")
p.add_argument("--loop", action="store_true"); p.add_argument("--fps", type=float, default=30); p.add_argument("--start", type=int); p.add_argument("--end", type=int)
a = p.parse_args(argv()); D = json.load(open(a.poses)); R = json.load(open(a.ref)); load_model(os.path.abspath(a.model)); arm = armature(); sc = bpy.context.scene
right, up, back = Vector(R["right"]), Vector(R["up"]), Vector(R["back"]); m = R["map"]; use = [n for n in BONES if n in D["bones"] and n in m]
s, e = a.start, a.end
if a.loop and s is None and D.get("loop"): s, e = D["loop"]["start"], D["loop"]["end"]
s = 0 if s is None else s; e = D["frames"] - 1 if e is None else e
dur = (e - s) / D["fps"]; K = max(2, round(dur * a.fps)); sc.render.fps = round(a.fps)
def sample(n, x):
    v = D["bones"][n]["angle"]; i = min(int(x), len(v) - 2); f = x - i; r = v[i] * (1 - f) + v[i + 1] * f
    if a.loop: gap = (v[e] - v[s] + 180) % 360 - 180; r -= gap * (x - s) / (e - s)
    return r
for x in list(bpy.data.actions): bpy.data.actions.remove(x)
arm.animation_data_clear()
for b in arm.pose.bones: b.rotation_mode = "QUATERNION"; b.matrix_basis = Matrix.Identity(4)
bpy.context.view_layer.update(); W = arm.matrix_world.to_3x3().normalized(); Wi = W.inverted()
depth = {n: (lambda q: (q[1] - q[0]).normalized().dot(back))(ends(arm, m, n)) for n in use}
act = bpy.data.actions.new(a.name); arm.animation_data_create().action = act; last = {}
for k in range(K + 1):
    x = s + (e - s) * k / K; sc.frame_set(k)
    for n in use: arm.pose.bones[m[n]].rotation_quaternion = (1, 0, 0, 0)
    bpy.context.view_layer.update()
    for n in use:                                                     # do pai para o filho
        pb = arm.pose.bones[m[n]]; t = math.radians(sample(n, x)); d = max(-.6, min(.6, depth[n])); c = math.sqrt(1 - d * d)
        want = Wi @ ((right * math.cos(t) + up * math.sin(t)) * c + back * d); q0, q1 = ends(arm, m, n); now = (Wi @ (q1 - q0)).normalized()
        q = now.rotation_difference(want); M = pb.matrix.copy(); loc = M.to_translation(); pb.matrix = Matrix.Translation(loc) @ (q.to_matrix() @ M.to_3x3()).to_4x4(); bpy.context.view_layer.update()
        r = pb.rotation_quaternion.copy()
        if n in last and r.dot(last[n]) < 0: r.negate()                 # mesmo hemisfério: sem volta de 360° entre quadros
        pb.rotation_quaternion = r; last[n] = r; pb.keyframe_insert("rotation_quaternion", frame=k)
sc.frame_start, sc.frame_end = 0, K
bpy.ops.export_scene.gltf(filepath=os.path.abspath(a.out), export_format="GLB", export_animations=True)
print(f"OK {len(use)} ossos, {K + 1} quadros a {a.fps:g} fps, {dur:.2f} s ->", a.out)
