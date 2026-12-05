"""Separate original FBX glass from body at near and mid; Blender background only."""
import bpy, bmesh, sys, hashlib, json, shutil
from pathlib import Path
from collections import Counter

src,out=map(lambda p:Path(p).resolve(),sys.argv[sys.argv.index('--')+1:])
out.mkdir(exist_ok=True,parents=True)
stem='NA_GlassGallery_24m'
pins=['6d70a42ce5ce7937e96767d7a63581d6cd6820a8327376c409151ccaee76d21a','8214c9a7979a5cef916075a1430bcb96eb3de6a8b29e663085a94c00c68574bb','8c469404a157eebfda53a3bdf3a8a3f7c3e05a8319c45b3b9b1882bcfc008906']
def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()
def load(p):
    bpy.ops.wm.read_factory_settings(use_empty=True)
    bpy.ops.import_scene.fbx(filepath=str(p),use_image_search=False)
    o,=[o for o in bpy.context.scene.objects if o.type=='MESH']
    assert o.matrix_world.translation.length<1e-6
    return o
def signature(o, include_uv=False):
    uv=o.data.uv_layers.active.data
    def encode(i):
        loop=o.data.loops[i]
        coords=tuple(round(float(c),5) for c in o.matrix_world@o.data.vertices[loop.vertex_index].co)
        return coords+tuple(round(float(c),5) for c in uv[i].uv) if include_uv else coords
    tri=[tuple(encode(i) for i in poly.loop_indices) for poly in o.data.polygons]
    return Counter(min(t[i:]+t[:i] for i in range(3)) for t in tri)
def as_bmesh(o):
    m=bmesh.new(); m.from_mesh(o.data); return m
def components(m):
    remaining=set(m.verts)
    while remaining:
        group={remaining.pop()}; queue=list(group)
        while queue:
            for e in queue.pop().link_edges:
                for v in e.verts:
                    if v in remaining:
                        remaining.remove(v); group.add(v); queue.append(v)
        yield group
def pane(g, matrix):
    pts=[matrix@v.co for v in g]
    spans=[max(v[i] for v in pts)-min(v[i] for v in pts) for i in range(3)]
    return len(g)==8 and all(abs(a-b)<1e-4 for a,b in zip(spans,(24,.065,3.5)))
def build(i,glass):
    name=stem+(f'_LOD{i}' if i else '')
    original=src/(name+'.fbx')
    assert sha(original)==pins[i]
    o=load(original)
    m=as_bmesh(o)
    groups=list(components(m))
    flags=[pane(g,o.matrix_world) for g in groups]
    assert sum(flags)==2
    bmesh.ops.delete(m,geom=[v for g,f in zip(groups,flags) if f!=glass for v in g],context='VERTS')
    if glass:
        assert len(m.faces)==24
        uv=m.loops.layers.uv.verify()
        for k,face in enumerate(m.faces):
            assert len(face.loops)==3
            x,y=k%6,k//6
            for loop,(u,v) in zip(face.loops,[(.12,.12),(.88,.12),(.12,.88)]):
                loop[uv].uv=((x+u)/6,(y+v)/4)
    m.to_mesh(o.data); m.free()
    name+= '_Gls' if glass else ''
    o.name=o.data.name=name
    assert len(o.data.materials)==0
    geom,uv=signature(o),signature(o,True)
    target=out/(name+'.fbx')
    bpy.ops.object.select_all(action='DESELECT')
    o.select_set(True)
    bpy.ops.export_scene.fbx(filepath=str(target),use_selection=True,axis_forward='-Z',axis_up='Y',add_leaf_bones=False)
    imported=load(target)
    assert imported.name==name and imported.data.name==name, (imported.name,imported.data.name,name)
    assert geom==signature(imported) and uv==signature(imported,True)
    if glass:
        m=as_bmesh(imported)
        assert all(e.is_manifold and e.is_contiguous for e in m.edges)
        assert len(list(components(m)))==2 and abs(m.calc_volume(signed=True)-2*24*.065*3.5)<1e-4
        m.free()
        uvs=imported.data.uv_layers.active.data
        cells=set()
        for p in imported.data.polygons:
            coords=[uvs[j].uv for j in p.loop_indices]
            cell={(int(u*6),int(v*4)) for u,v in coords}
            assert len(cell)==1
            cells|=cell
        assert len(cells)==24
    assert len(imported.data.materials)==0
    return geom, {'name':name,'triangles':sum(geom.values()),'sha256':sha(target),'materials':0}
records=[]
for i,expected in enumerate((288,192)):
    body,b=build(i,False)
    glass,g=build(i,True)
    assert (b['triangles'],g['triangles'])==(expected,24)
    name=stem+(f'_LOD{i}' if i else '')
    assert body+glass==signature(load(src/(name+'.fbx')))
    records.extend((b,g))
far=src/(stem+'_LOD2.fbx')
assert sha(far)==pins[2]
shutil.copyfile(far,out/far.name)
records.append({'name':far.stem,'triangles':144,'sha256':sha(out/far.name),'role':'byte-identical opaque far control; not a dedicated far glass candidate'})
(out/'receipt.json').write_text(json.dumps({'inputs_sha256':pins,'scope':'Independent offline Blender FBX readback; no CS2 acceptance','parts':records},indent=2)+'\n')
print(records)
