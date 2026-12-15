"""Build and verify the original SplitLevel 24 m blockout in Blender 4.3."""
import hashlib
import json
import os
from pathlib import Path

import bpy
from mathutils import Vector

OUT = Path(os.environ.get("SKYBRIDGE_OUT", "out/split-level")).resolve()
OUT.mkdir(parents=True, exist_ok=True)
NAME = "NA_SplitLevel_24m"
PORTS = ((-12,0,6.4),(12,0,7.4))
DECK_STATIONS = (-12,-10,10,12)

def deck(x):
    return 6.4 + min(1.0,max(0.0,(x+10)*0.05))

def prism(name,xs,y,w,upper,thickness):
    verts=[]
    for x in xs:
        z=upper(x)
        verts.extend(((x,y-w/2,z-thickness),(x,y+w/2,z-thickness),(x,y+w/2,z),(x,y-w/2,z)))
    faces=[(3,2,1,0)]
    for s in range(0,len(verts)-4,4):
        for j in range(4):
            k=(j+1)%4
            faces.append((s+j,s+k,s+4+k,s+4+j))
    faces.append(tuple(range(len(verts)-4,len(verts))))
    m=bpy.data.meshes.new(name)
    m.from_pydata(verts,[],faces)
    m.update()
    uv=m.uv_layers.new(name="UVMap")
    for p in m.polygons:
        axis=max(range(3),key=lambda i: abs(p.normal[i]))
        a,b=[i for i in range(3) if i!=axis]
        for i in p.loop_indices:
            v=verts[m.loops[i].vertex_index]
            uv.data[i].uv=((v[a]+12)/24,(v[b]+12)/24)
    o=bpy.data.objects.new(name,m)
    bpy.context.collection.objects.link(o)
    return o

def make(tier):
    bpy.ops.wm.read_factory_settings(use_empty=True)
    sc=bpy.context.scene; sc.unit_settings.system='METRIC'; sc.unit_settings.scale_length=1.0
    allparts=[prism("Continuous deck",DECK_STATIONS,0,4.2,deck,.56)]
    for side in (-1,1):
        y=1.94*side
        allparts.append(prism("Continuous top rail",DECK_STATIONS,y,.14,lambda x:deck(x)+1.16,.12))
        if tier<2:
            allparts.append(prism("Lower rail",DECK_STATIONS,y,.07,lambda x:deck(x)+.57,.065))
        for x in ((-11.8,-10,-7,-4,0,4,7,10,11.8),(-11.8,-7,0,7,11.8),(-11.8,0,11.8))[tier]:
            allparts.append(prism("Post",(x-.055,x+.055),y,.12,lambda _:deck(x)+1.04,1.042))
    for item in allparts: item.select_set(True)
    bpy.context.view_layer.objects.active=allparts[0]
    bpy.ops.object.join()
    o=bpy.context.object
    mod=o.modifiers.new("Triangulate","TRIANGULATE")
    bpy.ops.object.modifier_apply(modifier=mod.name)
    return o

def inspect(path):
    bpy.ops.wm.read_factory_settings(use_empty=True)
    bpy.ops.import_scene.fbx(filepath=str(path),use_image_search=False)
    mesh,=[o for o in bpy.context.scene.objects if o.type=="MESH"]
    assert mesh.matrix_world.translation.length<1e-5
    coords=[mesh.matrix_world@v.co for v in mesh.data.vertices]
    bounds=[[round(min(v[i] for v in coords),5),round(max(v[i] for v in coords),5)] for i in range(3)]
    assert bounds==[[-12.,12.],[-2.1,2.1],[5.84,8.56]],bounds
    data=mesh.data
    assert len(data.uv_layers)==1 and all(len(p.vertices)==3 and p.area>1e-7 for p in data.polygons)
    edge_counts={}
    volume=0
    for p in data.polygons:
        vs=[coords[i] for i in p.vertices]
        volume+=vs[0].dot(vs[1].cross(vs[2]))/6
        for a,b in p.edge_keys: edge_counts[a,b]=edge_counts.get((a,b),0)+1
    assert set(edge_counts.values())=={2} and volume>0
    stations=(-11.99,-11,-10,-9,-5,0,5,9,10,11,11.99)
    inv=mesh.matrix_world.inverted()
    for x in stations:
        for y in (-1.8,0,1.8):
            hit,pt,_,_=mesh.ray_cast(inv@Vector((x,y,20)),inv.to_3x3()@Vector((0,0,-1)))
            assert hit and abs((mesh.matrix_world@pt).z-deck(x))<1e-4,(x,y,pt)
        hit,pt,_,_=mesh.ray_cast(inv@Vector((x,0,0)),inv.to_3x3()@Vector((0,0,1)))
        assert hit and abs((mesh.matrix_world@pt).z-(deck(x)-.56))<1e-4,(x,pt)
    for x,y,z in PORTS:
        assert any((v-Vector((x,-2.1,z))).length<1e-4 for v in coords)
        assert any((v-Vector((x,2.1,z))).length<1e-4 for v in coords)
    return dict(file=path.name,triangles=len(data.polygons),bounds_m=bounds,
                top_and_bottom_raycast_stations=len(stations),sha256=hashlib.sha256(path.read_bytes()).hexdigest())

def main():
    report=[]
    for tier in range(3):
        o=make(tier)
        o.name=NAME+(f"_LOD{tier}" if tier else "")
        p=OUT/(o.name+".fbx")
        bpy.ops.export_scene.fbx(filepath=str(p),use_selection=True,axis_forward='-Z',axis_up='Y',add_leaf_bones=False)
        raw=p.read_bytes()
        assert raw.count(b"/foobar.fbx")==3 and not any(t in raw for t in (b"/workspace/",b"/home/",b"/Users/"))
        p.write_bytes(raw.replace(b"/foobar.fbx",b"offline.fbx"))
        report.append(inspect(p))
    tri=[x['triangles'] for x in report]
    assert tri[0]>tri[1]>tri[2],tri
    (OUT/'manifest.json').write_text(json.dumps(dict(status="offline geometry only",span_m=24,
      deck_width_m=4.2,min_guard_clearance_m=3.74,ports_m=PORTS,landings_m=[2,2],
      ramp_run_m=20,rise_m=1,slope_pct=5,lowest_soffit_z_m=5.84,lods=report),indent=2)+'\n')
    print("Verified:",tri)

main()
