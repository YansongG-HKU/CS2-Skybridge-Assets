# 24 m Glass Gallery: opaque material candidate

This is a model-stage comparison for draft PR #7. Use the original, separate `_Gls` pieces from that draft alongside the matching tier; this candidate does not replace the earlier opaque comparison or define transparency. The opaque shell retains 288 / 192 / 120 triangles; the three glass pieces still have 24 triangles each and were independently re-read from their pinned originals on the cloud computer.

The four atlas zones distinguish a pale limestone deck, a satin slate roof, muted bronze frames/brackets, and dark bronze handrails. Only the near and middle tiers retain separate rail geometry. A 6.5% margin within each tile keeps UV sampling away from tile borders. Blender 4.3.2 independently re-opened all three exported opaque FBXs and resolved the adjacent 512px BaseColor; indexed faces, world positions, and corner normals matched the split source exactly. Every resulting UV triangle has nonzero area. The 512px Normal is deliberately flat; MaskMap stores metallic in R and smoothness in A, with G/B zero.

No Editor import, transparency settings, road/path connections, game test, formal package, or publication. Normal and MaskMap are adjacent candidates, not proof of game binding. Compare actual appearance in Blender before final model sign-off.
