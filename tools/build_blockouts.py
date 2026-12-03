"""Generate original geometry-only blockouts; not game-ready assets."""
from pathlib import Path
from math import atan2,hypot
import json,hashlib,bpy

OUT=Path('out')
OUT.mkdir(exist_ok=True)

def box(name,at,size):
    bpy.ops.mesh.primitive_cube_add(size=1,location=at)
    o=bpy.context.object
    o.name=name
    o.dimensions=size
    bpy.ops.object.transform_apply(location=False,rotation=False,scale=True)
    return o

def beam(a,b,y,z0,z1,depth,w):
    o=box('Diagonal',((a+b)/2,y,(z0+z1)/2),(hypot(b-a,z1-z0),w,depth))
    o.rotation_euler[1]=-atan2(z1-z0,b-a)
    return o

def triangulate_join(name):
    for o in bpy.context.scene.objects:
        if o.type=='MESH':o.select_set(True)
    bpy.context.view_layer.objects.active=bpy.context.selected_objects[0]
    bpy.ops.object.join()
    o=bpy.context.object
    o.name=name
    bpy.context.scene.cursor.location=(0,0,0)
    bpy.ops.object.origin_set(type='ORIGIN_CURSOR')
    m=o.modifiers.new('Triangulate','TRIANGULATE')
    bpy.ops.object.modifier_apply(modifier=m.name)
    return o

def spec(family,L,W,Z,tier,name):
    bpy.ops.wm.read_factory_settings(use_empty=True)
    box('Deck',(0,0,Z-.28),(L,W,.56))
    for x in (-L/2+.26,L/2-.26):
        box('EndConnector',(x,0,Z-.17),(.52,W+.12,.34))
    bays={0:8,1:4,2:2}[tier]
    for side in (-1,1):
        y=side*(W/2-.10)
        if family=='OpenCanopy':
            box('Guardrail',(0,y,Z+1.04),(L,.12,.16))
            for i in range(bays+1):
                x=-L/2+.15+(L-.30)*i/bays
                box('CanopySupport',(x,y,Z+1.54),(.16,.16,3.08))
            if tier<2:box('LowerRail',(0,y,Z+.49),(L,.08,.08))
        elif family=='GlassGallery':
            # Per-family prototype: explicit placeholder glazing solids, not final material.
            box('GlazingPlaceholder',(0,y,Z+1.75),(L,.065,3.50))
            for i in range(bays+1):
                x=-L/2+.15+(L-.30)*i/bays
                box('Mullion',(x,y,Z+1.75),(.16,.18,3.50))
            if tier<2:box('Midrail',(0,y,Z+1.08),(L,.17,.15))
        else:
            z0,z1=Z+.10,Z+4.75
            for z in (z0,z1):box('TrussChord',(0,y,z),(L,.28,.32))
            for i in range(bays):
                a=-L/2+.14+(L-.28)*i/bays
                b=-L/2+.14+(L-.28)*(i+1)/bays
                beam(a,b,y,*( (z0,z1) if i%2==0 else (z1,z0)),.24,.23)
            if tier==0:
                for i in range(1,bays):
                    x=-L/2+L*i/bays
                    box('Vertical',(x,y,(z0+z1)/2),(.14,.14,z1-z0))
    if family=='OpenCanopy':
        box('RaisedCanopy',(0,-W*.255,Z+3.18),(L+.30,W*.51,.15))
        box('LowerCanopy',(0,W*.245,Z+3.02),(L+.30,W*.49,.15))
    elif family=='GlassGallery':box('Roof',(0,0,Z+3.59),(L+.16,W+.20,.25))
    else:box('TopDeckCover',(0,0,Z+4.96),(L,W,.20))
    return triangulate_join(name)

report={}
for family,L,W,Z in (('OpenCanopy',16,3.2,5.6),('GlassGallery',24,4.2,6.4),('HighTruss',32,5.2,18)):
    counts=[]
    for tier in range(3):
        name=f'NA_{family}_{L}m' + (f'_LOD{tier}' if tier else '')
        o=spec(family,L,W,Z,tier,name)
        target=OUT/(name+'.fbx')
        bpy.ops.export_scene.fbx(filepath=str(target.resolve()),use_selection=True,axis_forward='-Z',axis_up='Y',add_leaf_bones=False)
        bpy.ops.wm.read_factory_settings(use_empty=True)
        bpy.ops.import_scene.fbx(filepath=str(target.resolve()),use_image_search=False)
        meshes=[o for o in bpy.context.scene.objects if o.type=='MESH']
        assert len(meshes)==1
        o=meshes[0]
        assert o.matrix_world.translation.length<1e-5
        m=o.data
        assert len(m.uv_layers)==1 and all(p.area>1e-7 and len(p.vertices)==3 for p in m.polygons)
        coords=[o.matrix_world@v.co for v in m.vertices]
        bounds=[[min(v[i] for v in coords),max(v[i] for v in coords)] for i in range(3)]
        assert bounds[0][0] <= -L/2+.01 and bounds[0][1]>=L/2-.01
        assert abs(bounds[2][0]-(Z-.56)) < .25
        counts.append(dict(file=target.name,triangles=len(m.polygons),bounds=bounds,sha256=hashlib.sha256(target.read_bytes()).hexdigest()))
    assert counts[0]['triangles']>counts[1]['triangles']>counts[2]['triangles']
    report[family]=dict(span_m=L,overall_width_m=W,deck_z_m=Z,ports=[[-L/2,0,Z],[L/2,0,Z]],lod=counts)
(OUT/'report.json').write_text(json.dumps(report,indent=2)+'\n')
print({k:[r['triangles'] for r in v['lod']] for k,v in report.items()})
