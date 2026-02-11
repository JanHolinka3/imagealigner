# Survey Image Aligner – User Manual

**Version 1.0.0**  
**Blender 5.0.0 and later**

---

## 1. Introduction

Survey Image Aligner aligns an image plane object so that two chosen points on the image match two target positions in 3D space. It uses only the XY plane (rotation around Z, scale in XY, translation in XY); Z is left unchanged.

**Typical use**: You have a photo or blueprint on a plane and known survey points. You place two empties on the image at two recognizable features and two empties at the corresponding survey coordinates, then run the add-on to fit the image to the survey frame.

---

## 2. Installation

1. Install the add-on via **Edit → Preferences → Extensions → Install from Disk** (or equivalent in your Blender version).
2. Enable **Survey Image Aligner** in the add-on list.
3. Open the **N** sidebar in the 3D Viewport and switch to the **Survey** tab to see the panel.

---

## 3. Panel layout

- **Image object**: Object to align. **Mesh Plane** (Add → Image - Mesh Plane) or **Reference** (Add → Image - Reference).
- **Image Points**: Two empties on the image at the reference locations (Point 1, Point 2).
- **Space Points**: Two empties at the target world positions (Point 1, Point 2).

All four points must be **Empty** objects. Positions are taken from their world matrix (works with or without parenting).

---

## 4. Workflow

1. **Image object**  
   Create an image: **Mesh Plane** (Add → Image - Mesh Plane) or **Reference** (Add → Image - Reference). Assign it in **Image object**.

2. **Image points**  
   Place two empties on the image at two features you can identify in the survey (e.g. building corners, poles). Assign them as **Image Points** → Point 1 and Point 2.

3. **Space points**  
   Place two empties at the corresponding survey/world positions (e.g. from a survey import or manual input). Assign them as **Space Points** → Point 1 and Point 2.  
   **Important**: Point 1 on the image must correspond to Space Point 1, and Image Point 2 to Space Point 2.

4. **Align**  
   Click **Align Image Plane**. The add-on computes rotation (around Z), scale (XY), and translation (XY) and applies them to the image plane so that the two image points align with the two space points in XY.

You can run **Align Image Plane** again after moving empties or the plane; each run composes the new transform with the current one.

---

## 5. Troubleshooting

- **“Image points are too close together” / “Space points are too close together”**  
  The distance between the two image points or the two space points is too small. Move the empties farther apart.

- **Wrong scale or rotation**  
  Check that Image Point 1 corresponds to Space Point 1 and Image Point 2 to Space Point 2. Swapping one pair will give a different (often wrong) result.

- **Image plane jumps or looks wrong**  
  Ensure the image object is the one selected in **Image object** and that the two image empties are on that image (or where it is meant to be). Z is not changed; only XY transform is applied.

---

## 6. Technical note

The transform is a 2D similarity in XY: rotation around Z, uniform scale in X and Y, and translation. It is applied by composing a 4×4 matrix with the current `matrix_world` of the image plane object. All point positions are read from `matrix_world.translation` so that parenting and other transforms are respected.

---

**Survey Image Aligner v1.0.0** | Jan Holinka | GPL-3.0-or-later
