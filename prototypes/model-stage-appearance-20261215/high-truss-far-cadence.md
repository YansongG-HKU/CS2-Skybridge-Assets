# 32 m High Truss: keep the diagonal pattern at LOD2

![Fixed-view mid model, original far tier and eight-bay far candidate](high-truss-far-cadence.jpg)

The original far tier reduced each side to two long diagonals. The new trial preserves eight diagonal bays per side like the corrected middle tier, using 16 closed triangular-prism members (eight triangles each), inscribed within the corresponding rectangular middle-tier members. The two outer corners and whole exterior face remain; the inner corners are replaced with their midpoint. The other 96 far triangles, including roof, deck, chords and end plates, retain their geometry and UV assignments.

- Near/middle/far now 456/288/224 candidate triangles; far remains 50.9% below near and 22.2% below the corrected middle. Original far had 144.
- At 16 fixed-view occupancy comparisons, minimum overlap with the corrected middle tier was 76.01% → 94.45%; 12 improved and four unchanged. Against near, minimum 72.26% → 87.64%. No new hits outside the corrected middle in these samples. All 21 deck probes remain Z=18 m.
- Reopened in Blender 4.3.2 at 224 triangles; positions within 0.004 mm, retained/new UVs within 0.000000017, normal vectors within 0.000015 of export. No zero-area faces. Far diagonal UVs use the existing steel quadrant; the same 512 px candidate maps are bound for the fixed-camera render. No changes to any map bytes.
- Far candidate SHA-256: `4474c2dc79d1a9942f167494935257f5b602308892f77a9509d98a8d6d114fe5`. Only report and visual evidence are in this draft. Editor texture binding, walkability, runtime LOD transition and game performance are not established. No model binary upload, merge or release.
