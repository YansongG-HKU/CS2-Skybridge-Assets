# High Truss 32 m — bridge-end repair and offline model check

The trim collars and slab occupied the same end and upper planes. Recessed only the collar ends by 8 mm and their tops by 4 mm. The [before/after render](./high-truss-end-collar.jpg) shows the black band at the far end gone. In every tier, all 50 end-face probes now hit the slab, and deck attachment remains at X=±16 m and Z=18.00 m. UVs, maps and diagonal truss cadence are unchanged.

The assembled main, mid and far FBX models (456 / 288 / 224 triangles) reopened in Blender. Each passed 427 deck-strip probes and nine roof checks. No zero geometry or UV areas met the tested cutoffs. The walking-surface UVs map the same four deck corners at the 0.1 mm coordinate matching tolerance. Among 16 directions the minimum silhouette overlap was 94.02% mid and 90.34% far against main. The same three 512 maps were checked in Blender.

This passes the offline modeling check for this candidate. The Editor, game material binding, routing and packaging have not been tested and no asset bytes were uploaded.
