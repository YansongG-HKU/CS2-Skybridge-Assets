# 24 m Split Level | walking-surface UV and material trial

The two 2 m landings and the 20 m sloped run now share a single XY-projected chart in the existing walking-surface atlas tile. This avoids restarting the grain on each segment and keeps five shallow procedural joints aligned between all three models. The two terminal joints are at the slope breaks, not physical raised strips. No change to bridge geometry, end-port heights, ramp slope, clearance, or mesh visibility.

[Compare the previous main mesh and the new three tiers in Blender](./split-level-walking-surface.jpg). Fixed camera; original procedural base-color and tangent-normal artwork, not a CS2 screenshot. The three non-walking quadrants are pixel-identical to the four-zone draft for both maps. Inspecting the decoded images found 4,096 modified base-color pixels and 5,632 modified normal pixels, only in the walking tile. The prior MaskMap is untouched; the preview is not a MaskMap or ControlMask validation.

| Tier | Triangles | Updated walking UV corners | Other UV corners exact | Candidate FBX SHA-256 |
|---|---:|---:|---:|---|
| Main | 356 | 18 | 1050 | `3f0fd208a626071b2452cbf5b37f3a36bda525d973773d138ac3d8289ca4864c` |
| LOD1 | 260 | 18 | 762 | `de9c176b7426c9120a78e0363cce4e6dc98a12a94ad44a547283e174af697deb` |
| LOD2 | 156 | 18 | 450 | `cfb81e99adda42a1828c1673ba33c2aa0e3718111b48411ca3ec3ca4758e6b8a` |

Blender 4.3.2 read back the three FBX7400 candidates with the same indexed faces, per-vertex world positions, and corner normals as the prior four-zone candidates. The 512×512 BaseColor SHA-256 is `cfd1216426059b6d0085118160a5c83445b4d8489d382e1b1773d7cdddcb7f21`; Normal SHA-256 is `86a7c1e8683cfadfc704d505de472a1f8b70130d2009675362915de02a31a4f6`. The FBX candidates and new texture bytes remain separate as offline trials. No import, physics, pedestrian behavior, night channel binding, package or release claim.
