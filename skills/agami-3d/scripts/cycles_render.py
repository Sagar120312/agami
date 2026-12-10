"""Path-traced product renders with Blender Cycles (headless).
Usage: pip install bpy
  GLB=model.glb HDR=sky.hdr SHOT='{"out":"hero.png","cam":[5.6,1.5,6.8],"tgt":[0,0.8,0],"yaw":-0.35,"paint":"#e8741c"}' python3 cycles_render.py
Shot keys: out, w, h, spp, yaw, cam, tgt (three.js coords), fov, dof, paint, lamp, exposure, env, envrot,
  floor ('catcher' | 'glossy' | 'asphalt'), floorcol, floorrough, bgcol, showenv, transparent, lights[] (AREA/SPOT with n,e,loc,at,c,size,sy,angle; Blender coords).
"""
import bpy, math, os, sys, time, json
from mathutils import Vector
shot=json.loads(os.environ['SHOT'])
bpy.ops.wm.read_factory_settings(use_empty=True)
bpy.ops.import_scene.gltf(filepath=os.environ.get('GLB','model.glb'))
objs=[o for o in bpy.context.scene.objects]
root=bpy.data.objects.new('root',None);bpy.context.scene.collection.objects.link(root)
for o in objs:
    if o.parent is None:o.parent=root
root.rotation_euler[2]=shot.get('yaw',0)
def hexrgb(h):
    h=h.lstrip('#');c=[int(h[i:i+2],16)/255 for i in (0,2,4)]
    return [((x+.055)/1.055)**2.4 if x>.04045 else x/12.92 for x in c]+[1]
# tune materials
for m in bpy.data.materials:
    if not m.use_nodes:continue
    b=next((n for n in m.node_tree.nodes if n.type=='BSDF_PRINCIPLED'),None)
    if not b:continue
    coat=b.inputs['Coat Weight'].default_value
    em=b.inputs['Emission Strength'];ec=b.inputs['Emission Color'].default_value
    lit=sum(ec[:3])>.3 and em.default_value>0 and not b.inputs['Emission Color'].is_linked
    if coat>.5 and b.inputs['Base Color'].default_value[0]>.2 and not lit and b.inputs['Metallic'].default_value>.3:
        b.inputs['Base Color'].default_value=hexrgb(shot.get('paint','#e8741c'))
        b.inputs['Metallic'].default_value=.55;b.inputs['Roughness'].default_value=.32
        b.inputs['Coat Weight'].default_value=1;b.inputs['Coat Roughness'].default_value=.03
    if lit:em.default_value=shot.get('lamp',4.0)
    bc=b.inputs['Base Color'].default_value
    if not lit and coat<.5 and max(bc[:3])<.06 and b.inputs['Roughness'].default_value>.5:  # rubber, cladding: neutral near-black
        b.inputs['Base Color'].default_value=(.018,.019,.02,1)
    if b.inputs['Roughness'].default_value<.1 and b.inputs['Base Color'].default_value[0]<.1:  # glass
        b.inputs['Roughness'].default_value=.02;b.inputs['Coat Weight'].default_value=1
sc=bpy.context.scene;sc.render.engine='CYCLES';cy=sc.cycles;cy.device='CPU';cy.samples=shot.get('spp',64);cy.use_adaptive_sampling=True;cy.adaptive_threshold=.02
cy.use_denoising=True;cy.denoiser='OPENIMAGEDENOISE';cy.max_bounces=6;cy.glossy_bounces=4;cy.transmission_bounces=4;cy.diffuse_bounces=3
sc.render.threads_mode='FIXED';sc.render.threads=2
sc.render.resolution_x,sc.render.resolution_y=shot.get('w',1600),shot.get('h',900);sc.render.resolution_percentage=100
sc.view_settings.view_transform='AgX';sc.view_settings.exposure=shot.get('exposure',0);sc.view_settings.look=shot.get('look','AgX - Punchy')
# world
w=bpy.data.worlds.new('w');sc.world=w;w.use_nodes=True;nt=w.node_tree;bg=nt.nodes['Background']
env=nt.nodes.new('ShaderNodeTexEnvironment');env.image=bpy.data.images.load(os.path.abspath(os.environ.get('HDR','sky.hdr')))
mp=nt.nodes.new('ShaderNodeMapping');tc=nt.nodes.new('ShaderNodeTexCoord');nt.links.new(tc.outputs['Generated'],mp.inputs['Vector']);nt.links.new(mp.outputs['Vector'],env.inputs['Vector'])
mp.inputs['Rotation'].default_value[2]=shot.get('envrot',1.2);nt.links.new(env.outputs['Color'],bg.inputs['Color']);bg.inputs['Strength'].default_value=shot.get('env',1.0)
# floor
bpy.ops.mesh.primitive_plane_add(size=60);fl=bpy.context.object
mode=shot.get('floor','catcher')
if mode=='catcher':
    fl.is_shadow_catcher=True;sc.render.film_transparent=True
else:
    mat=bpy.data.materials.new('floor');mat.use_nodes=True;fb=mat.node_tree.nodes['Principled BSDF']
    fb.inputs['Base Color'].default_value=hexrgb(shot.get('floorcol','#141516'));fb.inputs['Roughness'].default_value=shot.get('floorrough',.25)
    if mode=='asphalt':
        nz=mat.node_tree.nodes.new('ShaderNodeTexNoise');nz.inputs['Scale'].default_value=180;bm=mat.node_tree.nodes.new('ShaderNodeBump');bm.inputs['Strength'].default_value=.35
        mat.node_tree.links.new(nz.outputs['Fac'],bm.inputs['Height']);mat.node_tree.links.new(bm.outputs['Normal'],fb.inputs['Normal'])
    fl.data.materials.append(mat);sc.render.film_transparent=shot.get('transparent',False)
    if not shot.get('showenv',False):
        lp=nt.nodes.new('ShaderNodeLightPath');mx=nt.nodes.new('ShaderNodeMixShader');bk=nt.nodes.new('ShaderNodeBackground');bk.inputs['Color'].default_value=hexrgb(shot.get('bgcol','#0d0e10'))
        out=nt.nodes['World Output'];nt.links.new(bg.outputs[0],mx.inputs[1]);nt.links.new(bk.outputs[0],mx.inputs[2]);nt.links.new(lp.outputs['Is Camera Ray'],mx.inputs[0]);nt.links.new(mx.outputs[0],out.inputs['Surface'])
# extra lights
for L in shot.get('lights',[]):
    ld=bpy.data.lights.new(L['n'],L['type']);ld.energy=L['e']
    if L['type']=='AREA':ld.size=L.get('size',4);ld.shape='RECTANGLE';ld.size_y=L.get('sy',2)
    if L['type']=='SPOT':ld.spot_size=L.get('angle',.9);ld.spot_blend=.6;ld.shadow_soft_size=.05
    ld.color=L.get('c',(1,1,1));lo=bpy.data.objects.new(L['n'],ld);sc.collection.objects.link(lo);lo.location=L['loc']
    t=bpy.data.objects.new(L['n']+'t',None);sc.collection.objects.link(t);t.location=L['at'];c=lo.constraints.new('TRACK_TO');c.target=t;c.track_axis='TRACK_NEGATIVE_Z';c.up_axis='UP_Y'
# camera: three (x,y,z) -> blender (x,-z,y)
def b3(v):return (v[0],-v[2],v[1])
cam=bpy.data.cameras.new('cam');cam.sensor_fit='VERTICAL';cam.angle_y=math.radians(shot.get('fov',30))
co=bpy.data.objects.new('cam',cam);sc.collection.objects.link(co);co.location=b3(shot['cam'])
tg=bpy.data.objects.new('tg',None);sc.collection.objects.link(tg);tg.location=b3(shot['tgt'])
c=co.constraints.new('TRACK_TO');c.target=tg;c.track_axis='TRACK_NEGATIVE_Z';c.up_axis='UP_Y';sc.camera=co
if shot.get('dof'):cam.dof.use_dof=True;cam.dof.focus_object=tg;cam.dof.aperture_fstop=shot['dof']
sc.render.image_settings.file_format='PNG';sc.render.image_settings.color_mode='RGBA' if sc.render.film_transparent else 'RGB'
sc.render.filepath=shot['out'];t0=time.time();bpy.ops.render.render(write_still=True);print('RENDERED',shot['out'],round(time.time()-t0,1),'s')
