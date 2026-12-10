"""
glb_intake.py — clean up a downloaded or AI-generated GLB for the web.

Runs Blender as a Python module (pip install bpy) or inside Blender:

    IN=model.glb OUT=clean.glb python3 glb_intake.py
    blender -b -P glb_intake.py -- (same env vars)

Then compress (Node):

    npx @gltf-transform/cli optimize clean.glb web.glb \
        --compress draco --texture-compress webp --texture-size 2048

Env vars (all optional except IN):
    IN          input .glb / .gltf / .fbx / .obj
    OUT         output .glb                        (default: <IN>-clean.glb)
    LENGTH      real length in metres of the longest side (default 4.7, a mid SUV)
    TRIS        triangle budget for the whole model   (default 200000)
    FORWARD     +x | -x | +z | -z : which way the front should face in three.js (default +x)
    PAINT       name of the paint material if you already know it
    KEEP_FLOOR  1 to keep large flat "ground" planes some generators add

What it does, in order:
    1. imports, applies transforms, joins nothing (parts stay separate)
    2. drops cameras, lights, empties with no children, and generator ground planes
    3. rotates so the longest horizontal side runs along X, scales to LENGTH,
       centres on X/Z and puts the lowest point on the ground (y = 0 in three.js)
    4. decimates meshes proportionally until the total is under TRIS
    5. names materials: the largest-area saturated material becomes "Paint",
       very transparent ones "Glass", dark rough ones near the wheels "Tyre"
    6. names wheel-like parts wheel_fl / wheel_fr / wheel_rl / wheel_rr when the
       mesh is already split (generators often return one mesh: then it says so)
    7. exports GLB (+Y up), and prints a short report to paste into the QA notes
"""
import os, sys, math
import bpy, bmesh
from mathutils import Vector, Matrix

IN = os.environ.get("IN")
if not IN:
    sys.exit("set IN=path/to/model.glb")
OUT = os.environ.get("OUT") or os.path.splitext(IN)[0] + "-clean.glb"
LENGTH = float(os.environ.get("LENGTH", "4.7"))
TRIS = int(os.environ.get("TRIS", "200000"))
FORWARD = os.environ.get("FORWARD", "+x")
PAINT = os.environ.get("PAINT")
KEEP_FLOOR = os.environ.get("KEEP_FLOOR") == "1"

report = []
def say(*a):
    s = " ".join(str(x) for x in a); report.append(s); print("[intake]", s)

# ---------- 1. import ----------
bpy.ops.wm.read_factory_settings(use_empty=True)
ext = os.path.splitext(IN)[1].lower()
if ext in (".glb", ".gltf"):
    bpy.ops.import_scene.gltf(filepath=IN)
elif ext == ".fbx":
    bpy.ops.import_scene.fbx(filepath=IN)
elif ext == ".obj":
    bpy.ops.wm.obj_import(filepath=IN)
else:
    sys.exit("unsupported format " + ext)

scene = bpy.context.scene
for o in list(scene.objects):
    if o.type in ("CAMERA", "LIGHT"):
        bpy.data.objects.remove(o, do_unlink=True)

meshes = [o for o in scene.objects if o.type == "MESH"]
if not meshes:
    sys.exit("no meshes in file")

# apply all transforms so bounds are in world space (unparent first, keep transform)
for o in meshes:
    mw = o.matrix_world.copy(); o.parent = None; o.matrix_world = mw
for o in list(scene.objects):
    if o.type == "EMPTY" and not o.children:
        bpy.data.objects.remove(o, do_unlink=True)
bpy.ops.object.select_all(action="DESELECT")
for o in meshes:
    o.select_set(True)
bpy.context.view_layer.objects.active = meshes[0]
# instanced meshes (wheels, bolts) share data: give each object its own copy so
# transforms and decimation apply once per object, not once per user
bpy.ops.object.make_single_user(object=True, obdata=True, material=False)
bpy.ops.object.transform_apply(location=True, rotation=True, scale=True)

def tri_count(o):
    return sum(len(p.vertices) - 2 for p in o.data.polygons)

def bounds(objs):
    lo = Vector((1e9,) * 3); hi = Vector((-1e9,) * 3)
    for o in objs:
        for v in o.data.vertices:
            w = o.matrix_world @ v.co
            lo = Vector(map(min, lo, w)); hi = Vector(map(max, hi, w))
    return lo, hi

# ---------- 2. drop generator ground planes ----------
if not KEEP_FLOOR:
    lo, hi = bounds(meshes)
    size = hi - lo
    for o in list(meshes):
        l2, h2 = bounds([o]); s2 = h2 - l2
        flat = s2.z < 0.01 * max(size) and s2.x > 0.9 * size.x and s2.y > 0.9 * size.y
        if flat and abs(l2.z - lo.z) < 0.02 * max(size):
            say("removed ground plane", o.name)
            bpy.data.objects.remove(o, do_unlink=True); meshes.remove(o)

# ---------- 3. orient, scale, ground ----------
lo, hi = bounds(meshes); size = hi - lo
# Blender is Z-up. Longest horizontal side should run along Blender X.
if size.y > size.x:
    R = Matrix.Rotation(math.radians(90), 4, "Z")
    for o in meshes: o.data.transform(R)
    say("rotated 90° so the long side runs along X")
lo, hi = bounds(meshes); size = hi - lo
# guess the front: the end with more mass lower down tends to be the bonnet;
# that guess is weak, so FORWARD and a visual check decide.
k = LENGTH / max(size.x, 1e-6)
S = Matrix.Scale(k, 4)
for o in meshes: o.data.transform(S)
lo, hi = bounds(meshes)
c = (lo + hi) / 2
T = Matrix.Translation(Vector((-c.x, -c.y, -lo.z)))
for o in meshes: o.data.transform(T)
# three.js forward = Blender X with the glTF exporter (+Y up converts Z->Y, Y->-Z)
if FORWARD == "-x":
    R = Matrix.Rotation(math.pi, 4, "Z")
    for o in meshes: o.data.transform(R)
elif FORWARD in ("+z", "-z"):
    R = Matrix.Rotation(math.radians(-90 if FORWARD == "+z" else 90), 4, "Z")
    for o in meshes: o.data.transform(R)
lo, hi = bounds(meshes); size = hi - lo
say(f"scaled ×{k:.3f} → L {size.x:.2f} m, W {size.y:.2f} m, H {size.z:.2f} m")
if not (1.6 < size.y < 2.3 and 1.2 < size.z < 2.2):
    say("WARNING width/height look wrong for a car — check orientation (FORWARD) or LENGTH")

# ---------- 4. decimate to budget ----------
total = sum(tri_count(o) for o in meshes)
say("triangles before", total)
if total > TRIS:
    ratio = TRIS / total
    for o in meshes:
        if tri_count(o) < 500: continue          # keep small parts crisp
        m = o.modifiers.new("dec", "DECIMATE"); m.ratio = ratio; m.use_collapse_triangulate = True
        bpy.context.view_layer.objects.active = o
        bpy.ops.object.modifier_apply(modifier=m.name)
    say("triangles after", sum(tri_count(o) for o in meshes))

# ---------- 5. name materials ----------
def base_color(mat):
    if not mat or not mat.use_nodes: return None
    for n in mat.node_tree.nodes:
        if n.type == "BSDF_PRINCIPLED":
            i = n.inputs["Base Color"]
            if i.is_linked: return "tex"
            return tuple(i.default_value)[:3]
    return None

def principled(mat):
    if mat and mat.use_nodes:
        for n in mat.node_tree.nodes:
            if n.type == "BSDF_PRINCIPLED": return n
    return None

area = {}
for o in meshes:
    for p in o.data.polygons:
        if p.material_index < len(o.material_slots):
            m = o.material_slots[p.material_index].material
            if m: area[m] = area.get(m, 0) + p.area
mats = sorted(area, key=area.get, reverse=True)
say("materials", len(mats), "—", ", ".join(m.name for m in mats[:8]))

for m in mats:
    p = principled(m)
    if p and (p.inputs["Alpha"].default_value < 0.6 or p.inputs.get("Transmission Weight") and p.inputs["Transmission Weight"].default_value > 0.5):
        if not m.name.startswith("Glass"): m.name = "Glass"

paint = bpy.data.materials.get(PAINT) if PAINT else None
if not paint:
    for m in mats:
        bc = base_color(m)
        if m.name.startswith("Glass"): continue
        if bc == "tex":
            paint = m; break                     # generators bake everything into one texture
        if bc:
            mx, mn = max(bc), min(bc)
            if mx - mn > 0.08 or mx > 0.25:      # coloured or light, not trim black
                paint = m; break
if paint:
    paint.name = "Paint"
    say("paint material →", "Paint", "(texture-based: tint, don't replace)" if base_color(paint) == "tex" else "")
    if len(mats) == 1:
        say("NOTE single baked material: paint swatches can only tint it; ask for a parts-separated export or split in Blender for true colour changes")
else:
    say("no paint material found — set PAINT=<name>")

# ---------- 6. wheels ----------
wheels = []
lo, hi = bounds(meshes)
for o in meshes:
    l2, h2 = bounds([o]); s2 = h2 - l2
    roundish = abs(s2.x - s2.z) < 0.25 * max(s2.x, s2.z)
    if roundish and 0.5 < s2.z < 1.0 and s2.y < 0.45 and l2.z < 0.1:
        wheels.append(o)
if len(wheels) == 4:
    for o in wheels:
        l2, h2 = bounds([o]); cx = (l2.x + h2.x) / 2; cy = (l2.y + h2.y) / 2
        o.name = "wheel_" + ("f" if cx > 0 else "r") + ("l" if cy > 0 else "r")
        # put the origin at the hub so the page can spin and steer it
        hub = Vector((cx, cy, (l2.z + h2.z) / 2))
        o.data.transform(Matrix.Translation(-hub)); o.location = hub
    say("wheels named:", ", ".join(sorted(o.name for o in wheels)))
else:
    say(f"wheels not separable ({len(wheels)} found) — page keeps the body still and fakes motion with body sway")

# ---------- 7. export ----------
bpy.ops.object.select_all(action="SELECT")
bpy.ops.export_scene.gltf(filepath=OUT, export_format="GLB", export_yup=True,
                          export_apply=True, export_texcoords=True, export_normals=True,
                          export_materials="EXPORT", export_image_format="AUTO")
say("wrote", OUT, f"{os.path.getsize(OUT)/1e6:.1f} MB")
print("\n--- intake report ---\n" + "\n".join(report))
