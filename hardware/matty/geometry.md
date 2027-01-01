# Matty floor visibility test

Use the [camera geometry simulator](../../simulations/camera-geometry.md) with `--setback` to calculate marks relative to this bumper zero.

Park on a level floor with the chassis straight and drive disabled. Use millimetres. Measure forward along the centreline of the front section, with zero at the front face of the unpressed bumper.

## Record the setup

| Quantity | Value |
|---|---|
| Robot ID, camera model, image resolution and crop | |
| Lens centre height above floor, h | |
| Lens setback behind bumper face, s | |
| Height of bumper top above floor, b | |
| Holder attachment points and hole spacing | |
| Space for pivot, cable bend and bumper travel | |
| Cardboard tool tip distance ahead of bumper | |
| Driving landmark height and distance | |

## Compare views

1. Lay a tape measure forward from zero. Place a high-contrast marker at a fixed distance as a driving landmark. Save a frame with the original holder.
2. Read the closest visible floor mark. Move a 50 mm ball towards the bumper until its contact point disappears. Record the last distance where the whole ball was visible, measured to the point directly below its centre.
3. Add a cardboard pointer at the proposed tool position. Check whether both the tip and ball are visible. If recording depth, check for valid readings on the ball separately from colour visibility.
4. Repeat with the camera tilted down. Count steps on the [indexed holder](camera-holder/README.md) from the original driving position, which may already be tilted. Measure actual pitch from horizontal, positive down. Recheck h and s if the lens moves. Save a frame or OSGAR log for each row.
5. Return to the original setting and compare the floor mark to check that the holder returns to the same angle.

| Setting | Pitch (°) | Nearest floor (mm) | Nearest full ball (mm) | Tip and ball visible? | Landmark visible? | Frame or log |
|---|---|---|---|---|---|---|
| Original | | | | | | |
| 1 step down (7.5°) | | | | | | |
| 2 steps down (15°) | | | | | | |
| Original restored | | | | | | |

## Is the limit the camera or the bumper?

In a side view, trace two lines from the lens to the ground. One follows the bottom of the image. The other just clears the bumper. The farther intersection determines where visible ground starts.

For a symmetric, rectified image let α be the downward pitch plus half the vertical field of view of the active stream. For 0° < α < 90°, a lens behind and above the bumper, and an opaque bumper whose front top edge blocks the view, the distances ahead of the bumper are

```text
image limit  = h / tan(α) − s
bumper limit = s × b / (h − b)
nearest visible floor = max(0, image limit, bumper limit)
```

For example, with h = 200 mm, s = 100 mm and b = 100 mm, the bumper hides the first 100 mm of floor. At α = 45° the image reaches that boundary. Tilting farther down cannot expose the hidden strip.

Use the measured view for a transparent or curved bumper, an offset tool or an asymmetric crop. If the measured limit differs from the estimate, check the housing and chassis for other obstructions.
