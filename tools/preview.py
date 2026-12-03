"""Render neutral-material screenshots of three LOD0 geometry prototypes."""
from pathlib import Path
from mathutils import Vector
import bpy

for name,c,z in (
    ('NA_OpenCanopy_16m',(.52,.27,.12),5.6),
    ('NA_GlassGallery_24m',(.22,.47,.58),6.4),
    ('NA_HighTruss_32m',(.37,.44,.49),18)):
    p=Path('out')/(name+'.fbx')
    bpy.ops.wm.read_factory_settings(use_empty=True)
    bpy.ops.import_scene.fbx(filepath=str(p.resolve()))
    scene=bpy.context.scene
    scene.render.engine='BLENDER_WORKBENCH'
    scene.render.resolution_x=740;scene.render.resolution_y=375;scene.render.resolution_percentage=100
    scene.render.image_settings.file_format='PNG'
    sh=scene.display.shading
    sh.light='STUDIO';sh.color_type='SINGLE';sh.single_color=c;sh.show_cavity=True;sh.cavity_type='BOTH';sh.background_type='WORLD'
    scene.world=bpy.data.worlds.new('Draft background');scene.world.color=(.19,.20,.23)
    cam=bpy.data.objects.new('PreviewCamera',bpy.data.cameras.new('PreviewCamera'));scene.collection.objects.link(cam);scene.camera=cam
    target=Vector((0,0,z+1.8));cam.location=target+Vector((19,-39,19));cam.rotation_euler=(target-cam.location).to_track_quat('-Z','Y').to_euler()
    cam.data.type='ORTHO';cam.data.ortho_scale=float(name.split('_')[-1][:-1])+4
    scene.render.filepath=str(Path('out',name+'-offline.png').resolve());bpy.ops.render.render(write_still=True)
