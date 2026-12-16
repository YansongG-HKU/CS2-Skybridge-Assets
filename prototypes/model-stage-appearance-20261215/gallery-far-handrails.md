# 24 m Glass Gallery: far-tier handrails

Carry both dark-bronze handrails from the middle mesh into the distant silhouette. The previous far-tier glass option omitted the rails, making the horizontal band disappear at distance. The two original rails require 24 triangles in total, raising the opaque far mesh from 120 to 144 triangles. It is still half the 288-triangle near opaque body. Each detached glass mesh remains exactly 24 triangles.

This is a separate model candidate, not a modification to the opaque-control export. Keep the previous roof, brackets, verticals, deck, end openings, glass geometry and map pixels. The added rails retain the middle geometry and fourth atlas quadrant, including the original UVs and shading normals. Fresh Blender FBX readback preserved positions, UVs and normals, with no zero-area geometry and with the adjacent 512px BaseColor resolved. The 21 deck height samples remain at Z=6.4 m across the old far, new far and middle meshes.

The lowest opaque silhouette overlap (IoU) with LOD1 over 16 views rose from 76.43% to 87.80%. 12 views improved and four end-on views were unchanged; all 11,040 new covered rays were inside LOD1, with no lost old coverage. Two of the smaller remaining differences are the omitted middle support pairs on either side; not every middle detail needs distant geometry.

The comparison uses the exact same detached far glass with a Blender-only preview shader. This evidence does not establish in-game transparency, automatic map binding, connectivity or Editor acceptance. No existing package or binary was published.
