# Glass Gallery 24 m: aligned far model candidate

This is a **model-stage variant**, not a release or Editor-tested asset. The existing opaque LOD2 control in `prototypes/glass-isolation/` is unchanged; pair this isolated variant only with the pinned near/mid hypothesis on PR #6. Keep these variants in separate folders.

The two side panes are now separated from the far body. Blender 4.3.2: LOD2 body 120 triangles plus two panes, 24 triangles total. Oriented world-space triangle multiset exactly equals the 144-triangle opaque source after split. Round trips preserved object/mesh names, UVs and zero pivot. Both glass components are individually closed and their 24 UV triangles occupy separate cells. The glass mesh intentionally has no FBX material assignment; CS2 rendering, game paths, supporting texture/material work and model completion are not established.

| File | SHA-256 |
|---|---|
| NA_GlassGallery_24m_LOD2.fbx | `1ce18323ba6bedbdba42f138889e6fad5bc313a06b68fe6892de2a44f5e6c6d1` |
| NA_GlassGallery_24m_LOD2_Gls.fbx | `4f3036d07935ecc66c9fc4b47d2df8252f7a0bc6b2383ed6945a477e748ac192` |

Parent far input SHA-256: `8c469404a157eebfda53a3bdf3a8a3f7c3e05a8319c45b3b9b1882bcfc008906`.
