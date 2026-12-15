# 32 m High Truss: keep the diagonal pattern at LOD1

![Original and revised truss geometry, same midrange viewpoint](high-truss-mid-cadence.jpg)

The old middle tier changed from eight diagonal bays per side to four longer bays. The local trial retains the main tier's 16 diagonals, roof, chords, deck and end plates. It removes 14 thin vertical pieces rather than changing the rhythm of the larger members.

- Main 456 triangles; old middle 192; trial middle 288, still 36.8% below main; far remains 144. Retained world positions read back within 0.004 mm, UVs exact, and retained corner normals within 0.000003 unit-vector distance. Overall extents and 21 deck-height probes including both ends stayed fixed (deck Z 18 m).
- In a fixed 16-view ray comparison against the main tower-free model, worst projected occupancy overlap rose from 71.64% to 92.78%. No new projected samples outside the main model in those views. This is sampled Blender model geometry, not a game LOD-distance or performance claim.
- Blender 4.3.2 independently reopened the candidate, loaded the adjacent BaseColor and manually bound the same 512 px Normal/MaskMap in the preview. No atlas changes. Local candidate SHA-256: `989122e26286b8c0512a52322f4d61293c93f4cb02a4580db9c69afde439a828`.
- Compare the far tier separately before model sign-off; its long diagonals may still pop. Only the picture and notes are in this draft. No FBX upload, game Editor, pathing, merge, or release.
