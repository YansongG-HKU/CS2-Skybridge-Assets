# Offline bridge port comparison

![Same-camera comparison of correct and reversed bridge orientation](gallery-split-joint.jpg)

Reopened the latest twelve body FBX: four families, each near/mid/far, with 13 cross-sections per file. Sampled the end floor 25 mm inboard and measured widths on a 10 mm grid. These are **model-local** heights, not universal mounting heights. Three detail tiers agree on port height and sampled end widths.

| Model | Left / right floor Z, m | Sampled end floor width, m | Centered sampled strip clear to 2.1 m, m |
|---|---:|---:|---:|
| 16 m Open Canopy | 5.60 / 5.60 | 3.31 | 2.87 |
| 24 m Glass Gallery | 6.40 / 6.40 | 4.31 | 3.82 |
| 24 m Split-level | 6.40 / 7.40 | 4.19 | 3.73 |
| 32 m High Truss | 18.00 / 18.00 | 5.31 | 4.71 |

The strip figures use body geometry only and a sample height, not building codes or an accessibility claim. The Gallery's lower connection to Split-level was then checked with Gallery glass geometry present. At each LOD all 119 floor rays across the central 3.6 m and ±0.25 m of the seam hit at 6.40 m (357/357), with no obstruction on the sampled vertical segment from 6.50 to 8.50 m. Reverse the split-level piece and the step is 1.00 m; pull it away by 0.20 m and 49/119 floor rays miss per LOD. End walls/rail returns and any façade transition are separate design work, not inferred from these tests.

All three separate Gallery glass meshes have UVs but no Blender material slot on reopen, so the preview uses an explicitly assigned illustrative glass material. Do not treat it as verified game appearance. No FBX changed in this round; no Asset Editor, game, network connection, or release test.
