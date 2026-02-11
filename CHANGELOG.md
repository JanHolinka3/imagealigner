# Changelog

All notable changes to the Survey Image Aligner add-on are documented in this file.

## [1.0.0] - 2026-02-11

### Added

- Align image plane from two point correspondences (two points on image, two in 3D space).
- Transform in XY only: rotation around Z, scale in X/Y, translation in XY; Z unchanged.
- Panel in 3D Viewport sidebar (Survey tab) with:
  - Image Plane selector (object to align).
  - Image Points: two empties on the image plane.
  - Space Points: two empties at target positions.
- Single operator: **Align Image Plane** – computes and applies transform (composed with current matrix_world).
- All positions read from `matrix_world.translation` (works with parenting).
- Validation: reports error if image or space point pairs are too close.

### Technical

- Minimum Blender: 5.0.0.
- License: GPL-3.0-or-later.
- No external dependencies; uses only `bpy` and `mathutils`.
