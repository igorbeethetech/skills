"""Partes comuns aos scripts de Blender: argumentos, importação, mapa de ossos e cores do esqueleto de referência."""
import json, os, sys

# Ossos canônicos, do pai para o filho, com uma cor (RGB) única por osso. Matizes bem separados resistem à
# compressão do vídeo, e uma cor por osso (não por membro) permite achar cada segmento sozinho.
BONES = {
    "spine": (None, 0), "head": ("spine", 30),
    "upper_arm.L": ("spine", 60), "forearm.L": ("upper_arm.L", 90),
    "upper_arm.R": ("spine", 120), "forearm.R": ("upper_arm.R", 150),
    "thigh.L": (None, 180), "shin.L": ("thigh.L", 210), "foot.L": ("shin.L", 240),
    "thigh.R": (None, 270), "shin.R": ("thigh.R", 300), "foot.R": ("shin.R", 330),
}
ALIASES = {
    "spine": ["spine", "mixamorig:spine", "spine_01", "torso", "chest"],
    "head": ["head", "mixamorig:head"],
    "upper_arm": ["upper_arm", "upperarm", "arm"], "forearm": ["forearm", "lowerarm"],
    "thigh": ["thigh", "upleg", "upperleg"], "shin": ["shin", "calf", "leg", "lowerleg"], "foot": ["foot"],
}


def color(name):
    import colorsys
    return colorsys.hsv_to_rgb(BONES[name][1] / 360, 1, 1)


def argv():
    """Funciona com `blender -b -P script.py -- args` e com `python script.py args` (módulo bpy)."""
    return sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else sys.argv[1:]


def load_model(path):
    import bpy
    ext = os.path.splitext(path)[1].lower()
    if ext == ".blend":
        bpy.ops.wm.open_mainfile(filepath=path); return
    bpy.ops.wm.read_factory_settings(use_empty=True)
    if ext in (".glb", ".gltf"):
        try: bpy.ops.import_scene.gltf(filepath=path)
        except RuntimeError as e: sys.exit(f"não importou: {e}\nSe for compressão meshopt (comum em geradores): npx @gltf-transform/cli copy entrada.glb saida.glb")
    elif ext == ".fbx": bpy.ops.import_scene.fbx(filepath=path)
    elif ext == ".obj": bpy.ops.wm.obj_import(filepath=path)
    else: sys.exit(f"formato não suportado: {ext}")


def armature():
    import bpy
    a = [o for o in bpy.data.objects if o.type == "ARMATURE"]
    if not a: sys.exit("nenhum esqueleto no arquivo")
    return max(a, key=lambda o: len(o.data.bones))


def _side(n):
    n = n.lower().replace("mixamorig:", "")
    if n.startswith("left") or n.endswith((".l", "_l", "-l")): return "L"
    if n.startswith("right") or n.endswith((".r", "_r", "-r")): return "R"
    return ""


def _stem(n):
    n = n.lower().replace("mixamorig:", "")
    for a in ("left", "right"):
        if n.startswith(a): n = n[len(a):]
    for a in (".l", "_l", "-l", ".r", "_r", "-r"):
        if n.endswith(a): n = n[:-2]
    return n.strip("_-. ")


def bone_map(arm, path=None):
    """Nome canônico -> osso do modelo. Um JSON em `path` vence a detecção automática."""
    names = [b.name for b in arm.data.bones]
    if path:
        m = json.load(open(path)); bad = [v for v in m.values() if v not in names]
        if bad: sys.exit(f"ossos do mapa que não existem: {bad}")
        return m
    out = {}
    for c in BONES:
        stem, _, side = c.partition(".")
        for alias in ALIASES[stem]:
            hit = [n for n in names if _side(n) == side and _stem(n) == alias.replace("mixamorig:", "")]
            if hit: out[c] = hit[0]; break
    miss = [c for c in BONES if c not in out]
    if miss: print("AVISO: sem correspondência para", miss, "- passe --map com um JSON {canônico: osso}")
    return out


def ends(arm, m, n):
    """Começo e fim do segmento canônico no mundo. O fim é o começo do próximo osso, porque a cauda que vem do glTF é
    arbitrária e a coluna costuma ter vários ossos."""
    pb = arm.pose.bones[m[n]]; kid = {"spine": "head"}.get(n) or next((k for k, (q, _) in BONES.items() if q == n), None)
    if kid in m: tip = arm.pose.bones[m[kid]].head
    else: c = [x for x in pb.children if (x.head - pb.head).length > 1e-4]; tip = c[0].head if c else pb.tail
    return arm.matrix_world @ pb.head, arm.matrix_world @ tip


def facing(arm, m):
    """(esquerda, frente, cima) do personagem, deduzidos das coxas ou dos braços: o modelo pode olhar para qualquer lado."""
    from mathutils import Vector
    up = Vector((0, 0, 1)); w = arm.matrix_world
    for b in ("thigh", "upper_arm"):
        if b + ".L" in m and b + ".R" in m:
            l = w @ arm.data.bones[m[b + ".L"]].head_local - w @ arm.data.bones[m[b + ".R"]].head_local; l.z = 0
            if l.length > 1e-4: l.normalize(); return l, l.cross(up), up
    return Vector((1, 0, 0)), Vector((0, -1, 0)), up
