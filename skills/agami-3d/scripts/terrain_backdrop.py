"""
terrain_backdrop.py — render a photoreal mountain backdrop (sky + terrain + haze)
with Blender Cycles, for use as a page background behind a 3D scene or as a hero image.

    pip install bpy numpy pillow       # Blender as a Python module
    OUT=backdrop W=2400 H=1350 TIME=day python3 terrain_backdrop.py

Env vars:
    OUT       output path without extension (writes OUT.png, 8-bit sRGB)
    W, H      size in pixels                                (default 1600x900)
    TIME      day | golden | dusk | night                   (default day)
    FOCAL     lens in mm across the longer side; longer = taller peaks (default 45;
              use about 70 for a portrait phone frame so the range keeps its size)
    SAMPLES   Cycles samples, denoised with OIDN            (default 24)
    SEED      terrain seed: keep it fixed so every TIME shows the same range
    HORIZON   0..1, where the horizon sits from the top     (default 0.62)
    SUN_AZ    sun direction in degrees, 0 = straight ahead  (default per TIME)
    PANO      1 = also write OUT.hdr, a linear equirectangular panorama (W = 2×H)
              from the same viewpoint, to use as the 3D scene's environment
              so reflections and ambient light match the backdrop

Same SEED, FOCAL and HORIZON across TIMEs gives frames that line up exactly, so
a page can crossfade between them as the story moves through the day.

Why this looks real where a CSS gradient and zigzag SVG do not:
    - heights are ridged fractal noise with domain warp: sharp ridgelines,
      rounded valleys, no repeated zigzag
    - snow sits where it would (high and not too steep), rock shows on cliffs
    - the sky is a physical scattering model, and it also lights the terrain
    - aerial perspective: each pixel fades toward the sky colour with distance,
      so far ranges go blue and pale, near ridges stay dark and contrasty
    - at night: moonlit terrain, stars with varied brightness, a faint Milky Way
"""
import os, math
import numpy as np

OUT = os.environ.get("OUT", "backdrop")
W = int(os.environ.get("W", "1600")); H = int(os.environ.get("H", "900"))
TIME = os.environ.get("TIME", "day")
FOCAL = float(os.environ.get("FOCAL", "45"))
SAMPLES = int(os.environ.get("SAMPLES", "24"))
SEED = int(os.environ.get("SEED", "7"))
PANO = os.environ.get("PANO") == "1"
HORIZON = 0.5 if PANO else float(os.environ.get("HORIZON", "0.62"))

# sun elevation (deg), azimuth (deg from view axis, + = right), exposure, haze scale (km)
PRESETS = {
    "day":    dict(el=24,  az=55,  exp=-3.0, haze=50, night=0),
    "golden": dict(el=3.0, az=38,  exp=-1.8, haze=60, night=0),
    "dusk":   dict(el=-2.0,az=40,  exp=1.3,  haze=50, night=0),
    "night":  dict(el=-14, az=80,  exp=0.0,  haze=30, night=1),
}
P = PRESETS[TIME]
if "SUN_AZ" in os.environ: P["az"] = float(os.environ["SUN_AZ"])

# ---------------- heightfield (numpy) ----------------
rng = np.random.default_rng(SEED)
perm = rng.permutation(256); perm = np.concatenate([perm, perm])
ang = rng.random(256) * 2 * np.pi
gx, gy = np.cos(ang), np.sin(ang)

def perlin(x, y):
    xi = np.floor(x).astype(int); yi = np.floor(y).astype(int)
    xf = x - xi; yf = y - yi; xi &= 255; yi &= 255
    def g(ix, iy, dx, dy):
        h = perm[perm[ix] + iy]
        return gx[h] * dx + gy[h] * dy
    u = xf * xf * xf * (xf * (xf * 6 - 15) + 10); v = yf * yf * yf * (yf * (yf * 6 - 15) + 10)
    n00 = g(xi, yi, xf, yf); n10 = g(xi + 1, yi, xf - 1, yf)
    n01 = g(xi, yi + 1, xf, yf - 1); n11 = g(xi + 1, yi + 1, xf - 1, yf - 1)
    return (n00 * (1 - u) + n10 * u) * (1 - v) + (n01 * (1 - u) + n11 * u) * v

def ridged(x, y, oct=9):
    total = np.zeros_like(x); amp = 1.0; freq = 1.0; w = np.ones_like(x); norm = 0
    for i in range(oct):
        n = 1 - np.abs(perlin(x * freq + 17 * i, y * freq - 9 * i))
        n = n * n * w
        w = np.clip(n * 1.6, 0, 1)
        total += n * amp; norm += amp
        amp *= 0.5; freq *= 2.03
    return total / norm

# grid: x across (km), y depth (km) spaced so screen rows get even detail
if PANO:
    # a full ring of terrain around the viewpoint, in the same world coordinates,
    # so the forward view of the panorama matches the backdrop frames
    NX, NY = 1400, 300
    d = np.geomspace(3.0, 90.0, NY)
    th = np.linspace(0, 2 * np.pi, NX)
    X = d[:, None] * np.sin(th)[None, :]; Y = d[:, None] * np.cos(th)[None, :]
else:
    NX, NY = 900, 340
    d = np.geomspace(5.0, 90.0, NY)               # distance from camera, km
    x = np.linspace(-1, 1, NX)
    X = x[None, :] * (d[:, None] * 0.55 + 6)      # widen with depth (view frustum)
    Y = np.repeat(d[:, None], NX, 1)
R = np.hypot(X, Y) if PANO else Y                 # distance used by the range masks
# domain warp so ridges wander
wx = perlin(X / 23 + 3.1, Y / 23) * 6; wy = perlin(X / 23 - 4.7, Y / 23 + 2) * 6
r = ridged((X + wx) / 11.0, (Y + wy) / 11.0)
r2 = ridged((X - wy) / 3.2 + 40, (Y + wx) / 3.2)
s = lambda a, b, t: np.clip((t - a) / (b - a), 0, 1) ** 2 * (3 - 2 * np.clip((t - a) / (b - a), 0, 1))
main = s(14, 32, R) * (1 - 0.35 * s(60, 90, R))      # the big range, 25–60 km away
foot = 1 - s(10, 22, R)                              # foothills nearby
Hm = (main * (r ** 1.6) * 6.4 + foot * r2 * 1.1 + 0.15 * r2) * 1000.0   # metres
Hm += 300
CAM_Z = 2200.0

# ---------------- Blender scene ----------------
import bpy
bpy.ops.wm.read_factory_settings(use_empty=True)
sc = bpy.context.scene

verts = np.stack([X * 1000, Y * 1000, Hm], -1).reshape(-1, 3)
faces = []
idx = np.arange(NX * NY).reshape(NY, NX)
a = idx[:-1, :-1].ravel(); b = idx[:-1, 1:].ravel(); c = idx[1:, 1:].ravel(); e = idx[1:, :-1].ravel()
faces = np.stack([a, b, c, e], -1)
me = bpy.data.meshes.new("terrain")
me.vertices.add(len(verts)); me.vertices.foreach_set("co", verts.astype(np.float32).ravel())
me.loops.add(faces.size); me.loops.foreach_set("vertex_index", faces.astype(np.int32).ravel())
me.polygons.add(len(faces))
me.polygons.foreach_set("loop_start", (np.arange(len(faces)) * 4).astype(np.int32))
me.polygons.foreach_set("loop_total", np.full(len(faces), 4, np.int32))
me.update(calc_edges=True); me.validate()
me.shade_smooth()
ob = bpy.data.objects.new("terrain", me); sc.collection.objects.link(ob)
# a wide floor under the heightfield so no frame ever shows the sky's empty ground
bpy.ops.mesh.primitive_plane_add(size=400000, location=(0, 60000, 250))
floor = bpy.context.active_object

# material: rock / scrub / snow by height, slope and noise
mat = bpy.data.materials.new("terrain"); mat.use_nodes = True
nt = mat.node_tree; N = nt.nodes; L = nt.links
bsdf = N["Principled BSDF"]
geo = N.new("ShaderNodeNewGeometry")
sep_n = N.new("ShaderNodeSeparateXYZ"); L.new(geo.outputs["Normal"], sep_n.inputs[0])
sep_p = N.new("ShaderNodeSeparateXYZ"); L.new(geo.outputs["Position"], sep_p.inputs[0])
noise = N.new("ShaderNodeTexNoise"); noise.inputs["Scale"].default_value = 0.004
noise.inputs["Detail"].default_value = 12; L.new(geo.outputs["Position"], noise.inputs["Vector"])
fine = N.new("ShaderNodeTexNoise"); fine.inputs["Scale"].default_value = 0.05
fine.inputs["Detail"].default_value = 8; L.new(geo.outputs["Position"], fine.inputs["Vector"])

def mr(src, a, b, c=0.0, d=1.0):
    m = N.new("ShaderNodeMapRange"); L.new(src, m.inputs["Value"])
    m.inputs["From Min"].default_value = a; m.inputs["From Max"].default_value = b
    m.inputs["To Min"].default_value = c; m.inputs["To Max"].default_value = d
    return m.outputs["Result"]
def op(kind, x, y):
    m = N.new("ShaderNodeMath"); m.operation = kind
    for i, v in enumerate((x, y)):
        if isinstance(v, float): m.inputs[i].default_value = v
        else: L.new(v, m.inputs[i])
    return m.outputs[0]

# snow line wobbles with noise; snow needs a flattish surface
h_noisy = op("ADD", sep_p.outputs["Z"], op("MULTIPLY", noise.outputs["Fac"], 1400.0))
snow_h = mr(h_noisy, 4300, 5000)
snow_s = mr(sep_n.outputs["Z"], 0.50, 0.72)
snow = op("MULTIPLY", snow_h, snow_s)
snow = op("MAXIMUM", snow, op("MULTIPLY", mr(h_noisy, 5600, 6200), mr(sep_n.outputs["Z"], 0.3, 0.5)))
veg = op("MULTIPLY", mr(sep_p.outputs["Z"], 2600, 1500), mr(sep_n.outputs["Z"], 0.6, 0.85))

rock = N.new("ShaderNodeMix"); rock.data_type = "RGBA"
L.new(fine.outputs["Fac"], rock.inputs["Factor"])
rock.inputs["A"].default_value = (0.060, 0.052, 0.045, 1); rock.inputs["B"].default_value = (0.13, 0.112, 0.095, 1)
scrub = N.new("ShaderNodeMix"); scrub.data_type = "RGBA"
L.new(veg, scrub.inputs["Factor"]); L.new(rock.outputs["Result"], scrub.inputs["A"])
scrub.inputs["B"].default_value = (0.030, 0.036, 0.018, 1)
col = N.new("ShaderNodeMix"); col.data_type = "RGBA"
L.new(snow, col.inputs["Factor"]); L.new(scrub.outputs["Result"], col.inputs["A"])
col.inputs["B"].default_value = (0.80, 0.83, 0.88, 1)
L.new(col.outputs["Result"], bsdf.inputs["Base Color"])
rough = N.new("ShaderNodeMix"); rough.data_type = "FLOAT"; L.new(snow, rough.inputs["Factor"])
rough.inputs["A"].default_value = 0.95; rough.inputs["B"].default_value = 0.6
L.new(rough.outputs["Result"], bsdf.inputs["Roughness"])
# terrain is seen at grazing angles: a default 0.5 specular turns every slope into a
# mirror of the bright sky (white, plastic-looking ground). Real ground self-shadows.
spec = N.new("ShaderNodeMix"); spec.data_type = "FLOAT"; L.new(snow, spec.inputs["Factor"])
spec.inputs["A"].default_value = 0.0; spec.inputs["B"].default_value = 0.25
L.new(spec.outputs["Result"], bsdf.inputs["Specular IOR Level"])
bump = N.new("ShaderNodeBump"); bump.inputs["Strength"].default_value = 0.35
L.new(fine.outputs["Fac"], bump.inputs["Height"]); L.new(bump.outputs["Normal"], bsdf.inputs["Normal"])
me.materials.append(mat); floor.data.materials.append(mat)

# sky: physical multiple-scattering model lights the scene
world = bpy.data.worlds.new("sky"); sc.world = world; world.use_nodes = True
wn = world.node_tree.nodes; wl = world.node_tree.links
sky = wn.new("ShaderNodeTexSky"); sky.sky_type = "MULTIPLE_SCATTERING"
sky.sun_elevation = math.radians(P["el"]); sky.sun_rotation = math.radians(90 - P["az"])
sky.altitude = 2200; sky.air_density = 1.0; sky.aerosol_density = {"day": 0.8, "golden": 2.2, "dusk": 1.8}.get(TIME, 1.0)
sky.sun_disc = True
bg = wn["Background"]; wl.new(sky.outputs["Color"], bg.inputs["Color"])
bg.inputs["Strength"].default_value = 1.0

if P["night"]:
    # moonlight: a cool, dim sun lamp; the sky node goes almost black, so set a night gradient
    sky.sun_disc = False
    grad = wn.new("ShaderNodeTexGradient"); tc = wn.new("ShaderNodeTexCoord")
    sepw = wn.new("ShaderNodeSeparateXYZ"); wl.new(tc.outputs["Generated"], sepw.inputs[0])
    ramp = wn.new("ShaderNodeValToRGB")
    wl.new(tc.outputs["Normal"], sepw.inputs[0]); wl.new(sepw.outputs["Z"], ramp.inputs["Fac"])
    ramp.color_ramp.elements[0].position = 0.0; ramp.color_ramp.elements[0].color = (0.010, 0.016, 0.034, 1)
    ramp.color_ramp.elements[1].position = 0.45; ramp.color_ramp.elements[1].color = (0.0010, 0.0016, 0.0050, 1)
    wl.new(ramp.outputs["Color"], bg.inputs["Color"])
    moon = bpy.data.lights.new("moon", "SUN"); moon.energy = 0.10; moon.color = (0.62, 0.72, 1.0)
    moon.angle = math.radians(0.6)
    mo = bpy.data.objects.new("moon", moon); sc.collection.objects.link(mo)
    mo.rotation_euler = (math.radians(90 - 28), 0, math.radians(180 + 40))

# camera: level, horizon placed by lens shift
cam = bpy.data.cameras.new("cam"); cam.lens = FOCAL; cam.sensor_fit = "AUTO"; cam.sensor_width = 36   # 36 mm across the longer side
cam.clip_start = 50; cam.clip_end = 200000
co = bpy.data.objects.new("cam", cam); sc.collection.objects.link(co); sc.camera = co
co.location = (0, 0, CAM_Z); co.rotation_euler = (math.radians(90), 0, 0)
cam.shift_y = 0 if PANO else (HORIZON - 0.5) * (H / max(W, H))
if PANO:
    cam.type = "PANO"; cam.panorama_type = "EQUIRECTANGULAR"

sc.render.engine = "CYCLES"; sc.cycles.device = "CPU"; sc.cycles.samples = SAMPLES
sc.cycles.use_denoising = True; sc.cycles.max_bounces = 3; sc.cycles.diffuse_bounces = 2
sc.render.resolution_x = W; sc.render.resolution_y = H; sc.render.resolution_percentage = 100
sc.render.film_transparent = False
sc.view_settings.view_transform = "AgX"; sc.view_settings.look = "AgX - Base Contrast"
sc.view_settings.exposure = P["exp"]

# render to EXR so the haze is composited in linear light
exr = OUT + "_raw.exr"
sc.render.image_settings.file_format = "OPEN_EXR"; sc.render.image_settings.color_depth = "32"
sc.render.filepath = exr
bpy.ops.render.render(write_still=True)

img = bpy.data.images.load(exr)
# sky-only pass at 1/8 size for the haze colour
ob.hide_render = True; floor.hide_render = True
sc.render.resolution_percentage = 12; sc.cycles.samples = 8
sc.render.filepath = OUT + "_sky.exr"; bpy.ops.render.render(write_still=True)
simg = bpy.data.images.load(OUT + "_sky.exr"); hz_w, hz_h = simg.size
haze_sky = np.array(simg.pixels[:], np.float32).reshape(hz_h, hz_w, 4)[::-1, :, :3]
ob.hide_render = False; floor.hide_render = False; sc.render.resolution_percentage = 100
pix = np.array(img.pixels[:], np.float32).reshape(H, W, 4)[::-1, :, :3]

# distance: re-render cheaply (1 sample) with an emission shader that outputs ray length in metres
sc.cycles.samples = 1; sc.cycles.use_denoising = False
sc.render.filepath = OUT + "_mist.exr"
# swap the terrain material for an emission of camera distance
dm = bpy.data.materials.new("depth"); dm.use_nodes = True
dn = dm.node_tree.nodes; dl = dm.node_tree.links
for n in list(dn): dn.remove(n)
lp = dn.new("ShaderNodeLightPath"); em = dn.new("ShaderNodeEmission"); outn = dn.new("ShaderNodeOutputMaterial")
dl.new(lp.outputs["Ray Length"], em.inputs["Strength"]); dl.new(em.outputs[0], outn.inputs[0])
me.materials[0] = dm; floor.data.materials[0] = dm
bg.inputs["Strength"].default_value = 0.0
sc.view_settings.view_transform = "Standard"; sc.view_settings.look = "None"; sc.view_settings.exposure = 0
sc.render.image_settings.file_format = "OPEN_EXR"
bpy.ops.render.render(write_still=True)
dimg = bpy.data.images.load(OUT + "_mist.exr")
dist = np.array(dimg.pixels[:], np.float32).reshape(H, W, 4)[::-1, :, 0]   # metres; 0 = sky

# ---------------- aerial perspective + finishing (numpy) ----------------
# the EXR combined pass is scene-linear before the view transform
lin = pix.copy()
sky_mask = dist <= 0
# haze colour per column = the sky's own radiance at the horizon in that direction
# (warm toward the sun, cooler away), from a small sky-only render. Sampling the sky
# just above the ridgeline instead streaks, because the ridge height varies.
hz = haze_sky[int(round((hz_h - 1) * HORIZON))]
haze_col = np.stack([np.interp(np.linspace(0, hz_w - 1, W), np.arange(hz_w), hz[:, c]) for c in range(3)], -1)
# blend with the visible sky just above the ridges so the haze matches what the eye
# compares it with; then pull it a little toward grey (scattering in thick air is pale)
band = lin[:int(H * HORIZON)][sky_mask[:int(H * HORIZON)]]
top = band[np.argsort(band.sum(1))[len(band) // 2:]].mean(0) if len(band) else haze_col.mean(0)
haze_col = 0.45 * haze_col + 0.55 * top[None, :]
g = haze_col.mean(1, keepdims=True); haze_col = 0.8 * haze_col + 0.2 * g
km = np.where(sky_mask, 0, dist / 1000.0)
T = np.exp(-km / P["haze"])[..., None]           # transmittance
lin = np.where(sky_mask[..., None], lin, lin * T + haze_col[None, :, :] * (1 - T) * 0.62)

if P["night"]:
    sr = np.random.default_rng(SEED + 99)
    n = int(W * H / 260)
    ys = sr.random(n) * H * HORIZON; xs = sr.random(n) * W
    # Milky Way: a soft diagonal band with more, fainter stars
    band = lambda xx, yy: np.exp(-((yy - (0.15 * H + 0.35 * xx)) / (0.09 * H)) ** 2)
    keep = sr.random(n) < 0.35 + 0.65 * band(xs, ys)
    xs, ys = xs[keep], ys[keep]
    mag = sr.pareto(2.2, len(xs)) * 0.02 + 0.008
    tint = np.array([[1.0, 0.92, 0.82], [0.85, 0.9, 1.0], [1, 1, 1]])[sr.integers(0, 3, len(xs))]
    for x0, y0, m, t in zip(xs.astype(int), ys.astype(int), mag, tint):
        if 0 <= y0 < H and sky_mask[y0, x0]:
            lin[y0, x0] += t * m
            if m > 0.05:
                for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                    yy, xx = y0 + dy, x0 + dx
                    if 0 <= yy < H and 0 <= xx < W and sky_mask[yy, xx]: lin[yy, xx] += t * m * 0.3
    yy, xx = np.mgrid[0:H, 0:W]
    glow = band(xx, yy) * 0.004 * (1 + 0.6 * np.sin(xx / 37.0) * np.cos(yy / 23.0))
    lin += (sky_mask * glow)[..., None] * np.array([0.9, 0.92, 1.0])

# view transform: write linear back to a Blender image and save through AgX
out = bpy.data.images.new("out", W, H, float_buffer=True)
rgba = np.concatenate([lin, np.ones((H, W, 1), np.float32)], -1)[::-1]
out.pixels.foreach_set(rgba.astype(np.float32).ravel())
sc.view_settings.view_transform = "AgX"; sc.view_settings.look = "AgX - Base Contrast"
sc.view_settings.exposure = P["exp"]
sc.render.image_settings.file_format = "PNG"; sc.render.image_settings.color_depth = "8"
sc.render.image_settings.color_management = "FOLLOW_SCENE"
out.save_render(OUT + ".png", scene=sc)
if PANO:
    # linear radiance for image-based lighting; exposure applied so it matches the PNG
    k = 2.0 ** P["exp"]
    hdr = bpy.data.images.new("hdr", W, H, float_buffer=True)
    hdr.pixels.foreach_set((np.concatenate([lin * k, np.ones((H, W, 1), np.float32)], -1)[::-1]).astype(np.float32).ravel())
    hdr.filepath_raw = os.path.abspath(OUT + ".hdr"); hdr.file_format = "HDR"; hdr.save()
    print("wrote", OUT + ".hdr")
print("wrote", OUT + ".png")
