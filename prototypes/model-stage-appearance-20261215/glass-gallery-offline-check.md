# Glass Gallery 24 m — offline check of body and glass

The black strip at the bridge end came from the collar and slab sharing the same end and top planes. The three corrected body meshes hold the collar 8 mm behind the end and 4 mm below the top. [Blender before and after](./glass-gallery-end-collar.jpg) shows both the black strip and the broken dark patch across the deck gone. In each LOD, all 50 end-face probes select the slab; the X±12 m connections and Z6.40 m walking plane are unchanged.

The opaque 288/192/144-triangle meshes and three separate 24-triangle glass components re-open in Blender, with unchanged glass files and body texture maps. Each tier passed 427 clear floor probes and 72 side glass hits. The body near-to-mid/far minimum silhouette overlaps over 16 views were 92.31%/90.11%. The translucent Blender shader is illustrative and does not establish CS2 glass binding.

[Four-model offline review board](./skybridge-four-offline-models.jpg): Open Canopy 16 m, Glass Gallery 24 m, Split-Level 24 m, High Truss 32 m. These four existing variants passed the model-only checks. The rest of the project remains at the all-models-first gate; no Editor import, gameplay, package, or asset-file publication was performed.
