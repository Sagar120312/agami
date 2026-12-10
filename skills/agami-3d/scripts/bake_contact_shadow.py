"""
bake_contact_shadow.py — bake a soft contact (ambient occlusion) shadow for a
model into a PNG, the way the three.js car example ships `ferrari_ao.png`.

    IN=car.glb OUT=car_ao.png python3 bake_contact_shadow.py      (pip install bpy)

Env vars:
    IN        model (.glb/.gltf), +Y up in glTF, standing on y = 0
    OUT       PNG to write (greyscale, white = no shadow)
    MARGIN    metres of soft falloff around the footprint     (default 0.6)
    PX        pixels per metre                                 (default 160)
    SAMPLES   Cycles samples (denoised)                        (default 64)

Prints the plane size in metres and the centre offset to use in three.js:

    const ao = new THREE.Mesh(new THREE.PlaneGeometry(W, D),
      new THREE.MeshBasicMaterial({ map: tex, blending: THREE.MultiplyBlending,
        transparent: true, premultipliedAlpha: true, toneMapped: false, depthWrite: false }));
    ao.rotation.x = -Math.PI / 2; ao.position.set(cx, 0.004, cz); ao.renderOrder = 2;
    car.add(ao)   // in the body/chassis group that does NOT roll with suspension

Why: a real object on the ground has a dark, soft occlusion where it meets it.
A shadow map from one light gives a hard directional shadow but no contact,
so the object floats. The baked AO costs one texture and no runtime work.
"""
import os, math
import bpy
from mathutils import Vector

IN = os.environ["IN"]; OUT = os.environ.get("OUT", "contact_ao.png")
MARGIN = float(os.environ.get("MARGIN", "0.6")); PX = float(os.environ.get("PX", "160"))
SAMPLES = int(os.environ.get("SAMPLES", "64"))

bpy.ops.wm.read_factory_settings(use_empty=True)
sc = bpy.context.scene
bpy.ops.import_scene.gltf(filepath=IN)
objs = [o for o in sc.objects if o.type == "MESH"]
lo = Vector((1e9,) * 3); hi = Vector((-1e9,) * 3)
for o in objs:
    for c in o.bound_box:
        w = o.matrix_world @ Vector(c)
        lo = Vector(map(min, lo, w)); hi = Vector(map(max, hi, w))
    o.visible_camera = False            # the model casts occlusion but is not seen
    o.visible_glossy = False

# footprint in Blender XY (glTF X -> X, glTF Z -> -Y)
w = (hi.x - lo.x) + 2 * MARGIN; d = (hi.y - lo.y) + 2 * MARGIN
cx = (hi.x + lo.x) / 2; cy = (hi.y + lo.y) / 2
bpy.ops.mesh.primitive_plane_add(size=1, location=(cx, cy, lo.z + 0.001))
plane = bpy.context.active_object; plane.scale = (w, d, 1)
m = bpy.data.materials.new("white"); m.use_nodes = True
b = m.node_tree.nodes["Principled BSDF"]; b.inputs["Base Color"].default_value = (1, 1, 1, 1)
b.inputs["Roughness"].default_value = 1; b.inputs["Specular IOR Level"].default_value = 0
plane.data.materials.append(m)

# uniform white sky: what reaches the plane is exactly its ambient occlusion
world = bpy.data.worlds.new("w"); sc.world = world; world.use_nodes = True
world.node_tree.nodes["Background"].inputs["Color"].default_value = (1, 1, 1, 1)

cam = bpy.data.cameras.new("c"); cam.type = "ORTHO"; cam.ortho_scale = max(w, d)
co = bpy.data.objects.new("c", cam); sc.collection.objects.link(co); sc.camera = co
co.location = (cx, cy, hi.z + 5); co.rotation_euler = (0, 0, 0)
sc.render.resolution_x = int(w * PX); sc.render.resolution_y = int(d * PX)
cam.sensor_fit = "AUTO"
sc.render.engine = "CYCLES"; sc.cycles.device = "CPU"; sc.cycles.samples = SAMPLES
sc.cycles.use_denoising = True; sc.cycles.max_bounces = 2
sc.view_settings.view_transform = "Standard"; sc.view_settings.look = "None"
sc.view_settings.exposure = 0; sc.render.film_transparent = False
sc.render.image_settings.file_format = "PNG"; sc.render.image_settings.color_mode = "BW"
sc.render.filepath = os.path.abspath(OUT)
bpy.ops.render.render(write_still=True)

# normalise so open ground is pure white, and fade the border to white, so the
# multiply-blended plane never shows a rectangle edge
import numpy as np
img = bpy.data.images.load(os.path.abspath(OUT)); W_, H_ = img.size
a = np.array(img.pixels[:], np.float32).reshape(H_, W_, 4)[..., 0]
a = np.clip(a / max(np.percentile(a, 99.5), 1e-3), 0, 1)
yy, xx = np.mgrid[0:H_, 0:W_]
edge = np.minimum.reduce([xx, W_ - 1 - xx, yy, H_ - 1 - yy]) / (0.12 * min(W_, H_))
t = np.clip(edge, 0, 1); t = t * t * (3 - 2 * t)
a = 1 - (1 - a) * t
out = np.stack([a, a, a, np.ones_like(a)], -1).astype(np.float32)
img.pixels.foreach_set(out.ravel()); img.filepath_raw = os.path.abspath(OUT); img.file_format = "PNG"; img.save()
# three.js: plane X = Blender X, plane depth runs along three.js Z = -Blender Y
print(f"[ao] wrote {OUT}  plane W={w:.3f} D={d:.3f}  centre x={cx:.3f} z={-cy:.3f}  ground y={lo.z:.3f}")
