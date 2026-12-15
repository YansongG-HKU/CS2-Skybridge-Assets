# Split-Level 24 m — offline model gate passed

Final offline candidate combines the continuous deck UV work and the restored far lower rails. All three FBX meshes reopened in Blender (356 / 260 / 212 triangles). No zero-area geometry or collapsed UV triangle met the audit thresholds. All three LODs share the same continuous mapping on the six walking-surface triangles. The named 512×512 base color opened on readback, and the same base color, normal and material masks were bound and checked in a matching Blender preview.

Each LOD passed 427 central strip probes across both landings and the 20 m ramp, with floor heights of 6.40→7.40 m and no intervening modeled obstruction at the sampled points. Across 16 sampled orthographic directions the minimum silhouette IoU against main was 97.59% mid and 96.85% far. [Three tiers with identical lighting and camera](./split-level-final-offline-three-tiers.jpg) show that distance reduces post count, not lower rail continuity or the bridge's profile.

**Modeling only:** no CS2 asset import, pathfinding, game material binding or publication checked. No mesh/texture files uploaded. Keep Editor, gameplay and package steps waiting on the other models.
