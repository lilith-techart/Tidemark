import bpy, math, sys, random
from pathlib import Path
from mathutils import Vector
args=sys.argv[sys.argv.index('--')+1:] if '--' in sys.argv else []
out=Path(args[0] if args else 'out').resolve()
out.mkdir(parents=True,exist_ok=True)
scene=bpy.context.scene
def check():
    planks=sorted((o for o in scene.objects if o.name.startswith('Plank_')),key=lambda o:o.name)
    assert len(planks)==24, len(planks)
    assert all(abs((b.location.x-a.location.x)-.4)<1e-4 for a,b in zip(planks,planks[1:]))
    assert all(abs(o.location.z+o.dimensions.z/2-1)<1e-4 for o in planks)
    assert sum(o.name.startswith('Pile_') for o in scene.objects)==12
    assert sum(o.name.startswith('Rock_') for o in scene.objects)==13
    assert scene.objects.get('Tower') and scene.objects.get('Sea') and scene.camera.name=='ReferenceCamera'
    report="PASS: 24 planks, 0.40 m pitch, 1.00 m deck, 12 piles, 13 rocks, tower, sea and camera.\n"
    (out/'check.txt').write_text(report,encoding='utf-8')
    print(report)
if 'verify' in args:
    check()
    sys.exit(0)
bpy.ops.object.select_all(action='SELECT');bpy.ops.object.delete(use_global=False)
scene.unit_settings.system='METRIC'
def mat(n,c):
    m=bpy.data.materials.new(n);m.diffuse_color=(*c,1);return m
sea=mat('Sea glass',(.06,.32,.38)); rock=mat('Slate',(.32,.42,.39))
woods=[mat('Cedar '+str(i),(.27+i*.035,.14+i*.018,.075+i*.009)) for i in range(4)]
ivory=mat('Limestone',(.87,.77,.57));red=mat('Rust red',(.55,.13,.085));lamp=mat('Amber',(.99,.56,.13))
def style(o,n,m):
    o.name=n;o.data.materials.append(m);return o
def box(n,loc,dim,m):
    bpy.ops.mesh.primitive_cube_add(size=1,location=loc)
    o=style(bpy.context.object,n,m);o.dimensions=dim
    bpy.ops.object.transform_apply(location=False,rotation=False,scale=True)
    return o
def cyl(n,x,z,r1,r2,depth,m):
    bpy.ops.mesh.primitive_cone_add(vertices=24,radius1=r1,radius2=r2,depth=depth,location=(x,0,z))
    return style(bpy.context.object,n,m)
box('Sea',(4,0,-.12),(100,100,.2),sea)
rng=random.Random(301)
for i in range(13):
    a=i*math.tau/13
    bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=1,location=(13+3.3*math.cos(a),2.9*math.sin(a),.45+rng.random()*.70))
    o=style(bpy.context.object,f'Rock_{i:02}',rock)
    o.scale=(1.3+rng.random(),1.2+rng.random(),.9+rng.random());o.rotation_euler.z=rng.random()*math.tau
box('Lighthouse apron',(12.7,0,.98),(5.2,4.4,.35),rock)
for i in range(24):
    box(f'Plank_{i:02}',(.4*i+.8,0,.94),(.375,2.12,.12),woods[i%4])
for i in range(6):
    for side in [-1,1]:
        x=.85+i*1.8;y=side*.95
        box(f'Pile_{i:02}_{side}',(x,y,.48),(.22,.22,1.95),woods[0])
for side in [-1,1]:
    box(f'Rail_{side}',(5.35,side*.95,1.43),(9.2,.07,.08),woods[1])
cyl('Tower',13.6,3.05,.9,.65,3.8,ivory)
cyl('Gallery',13.6,4.94,.92,.92,.20,red)
cyl('Lantern',13.6,5.37,.56,.56,.73,lamp)
cyl('Roof',13.6,5.94,.77,.03,.56,red)
box('Tower door',(12.71,0,1.75),(.18,.42,1.2),woods[0])
bpy.ops.object.camera_add(location=(-2.8,-11.5,6.8))
cam=bpy.context.object;cam.name='ReferenceCamera'
cam.rotation_euler=(Vector((8.4,0,2.0))-cam.location).to_track_quat('-Z','Y').to_euler()
cam.data.type='ORTHO';cam.data.ortho_scale=20.5;scene.camera=cam
scene.render.engine='BLENDER_WORKBENCH'
sh=scene.display.shading
sh.light='STUDIO';sh.color_type='MATERIAL';sh.show_shadows=True;sh.show_cavity=True;sh.cavity_type='BOTH'
scene.render.resolution_x=1100;scene.render.resolution_y=660;scene.render.resolution_percentage=100
scene.render.image_settings.file_format='PNG'
scene.render.filepath='//reference.png'
check()
bpy.ops.wm.save_as_mainfile(filepath=str(out/'coast.blend'))
if 'render' in args:
    scene.render.filepath=str(out/'reference.png');bpy.ops.render.render(write_still=True)
