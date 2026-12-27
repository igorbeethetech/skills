"""Leva um modelo gerado por IA (ou baixado) para o padrão do jogo: tamanho real, origem, malha e textura no teto, GLB.

  blender -b -P normalize_asset.py -- entrada.glb --out saida.glb (--height 1.8 | --length 0.95) [--tris 4000] [--tex 1024]
      [--origin base|center] [--rotate 0,0,90] [--grip 0.2]

--height mede no eixo Z; --length no maior eixo. --rotate gira em graus (X,Y,Z do Blender) antes de medir.
--grip põe a origem num ponto do maior eixo (0 = ponta de menor coordenada, 1 = a outra): use para o cabo ficar na mão.
Só para objetos sem esqueleto. Reduzir demais risca painéis lisos: nesse caso, repasse a pintura para uma UV nova (bake)."""
import argparse, math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from rig_common import argv, load_model
import bpy, bmesh, numpy as np
from mathutils import Euler, Matrix

p = argparse.ArgumentParser(); p.add_argument("model"); p.add_argument("--out", required=True); g = p.add_mutually_exclusive_group(required=True); g.add_argument("--height", type=float); g.add_argument("--length", type=float)
p.add_argument("--tris", type=int, default=4000); p.add_argument("--tex", type=int, default=1024); p.add_argument("--origin", choices=["base", "center"], default="base"); p.add_argument("--rotate", default="0,0,0"); p.add_argument("--grip", type=float)
a = p.parse_args(argv()); load_model(os.path.abspath(a.model))
if any(o.type == "ARMATURE" for o in bpy.data.objects): sys.exit("tem esqueleto: este script é só para objetos estáticos")
ms = [o for o in bpy.data.objects if o.type == "MESH"] or sys.exit("sem malha"); bpy.ops.object.select_all(action="DESELECT")
for o in ms: mw = o.matrix_world.copy(); o.parent = None; o.data = o.data.copy(); o.data.transform(mw); o.matrix_world = Matrix.Identity(4); o.select_set(True)
bpy.context.view_layer.objects.active = ms[0]
if len(ms) > 1: bpy.ops.object.join()
o = bpy.context.object; me = o.data; me.transform(Euler([math.radians(float(x)) for x in a.rotate.split(",")]).to_matrix().to_4x4())
tri = lambda: sum(len(f.vertices) - 2 for f in me.polygons)
before = tri(); b = bmesh.new(); b.from_mesh(me); size0 = max(o.dimensions) or 1; bmesh.ops.remove_doubles(b, verts=b.verts, dist=size0 * 1e-5); b.to_mesh(me); b.free()   # solda antes de reduzir, senão a emenda abre
if tri() > a.tris:
    m = o.modifiers.new("d", "DECIMATE"); m.ratio = a.tris / tri(); bpy.ops.object.modifier_apply(modifier="d")
box = lambda: (lambda v: (v.min(0), v.max(0)))(np.array([tuple(x.co) for x in me.vertices]))
lo, hi = box(); ext = hi - lo; k = a.height / ext[2] if a.height else a.length / ext.max(); me.transform(Matrix.Scale(k, 4)); lo, hi = box(); c = (lo + hi) / 2; org = np.array([c[0], c[1], lo[2]]) if a.origin == "base" else c.copy()
if a.grip is not None: ax = int((hi - lo).argmax()); org = c.copy(); org[ax] = lo[ax] + (hi - lo)[ax] * a.grip
me.transform(Matrix.Translation([-float(x) for x in org])); me.update()
for i in bpy.data.images:
    if max(i.size) > a.tex: s = a.tex / max(i.size); i.scale(max(1, int(i.size[0] * s)), max(1, int(i.size[1] * s)))
b = bmesh.new(); b.from_mesh(me); open_ = sum(e.is_boundary for e in b.edges); b.free(); o.name = os.path.splitext(os.path.basename(a.out))[0]
bpy.ops.object.select_all(action="DESELECT"); o.select_set(True); bpy.ops.export_scene.gltf(filepath=os.path.abspath(a.out), export_format="GLB", use_selection=True); lo, hi = box()
print(f"OK {a.out}: {before} -> {tri()} triângulos; tamanho {' x '.join(f'{x:.3f}' for x in hi - lo)} m; {len(o.material_slots)} material(is); {open_} aresta(s) aberta(s); textura até {max([max(i.size) for i in bpy.data.images if i.size[0]] or [0])} px")
