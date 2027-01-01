# Where should the apple go?

Start with an empty floor and a tape running forward along Matty's centreline. For these predictions, zero is directly below the lens. Place the apple so the point under its centre sits on the mark. Record the diameter. Start at 1500 mm, then approach the camera through the marks for each setting.

## M04 trial sheet

| Downward pitch | RGB floor limit | Left floor limit | Suggested marks, far to near (mm) |
|---|---:|---:|---|
| 0° | 962 mm | 571 mm | 1000, 950, 900, 600, 550, 500 |
| 7.5° | 643 mm | 423 mm | 700, 650, 600, 450, 400, 350 |
| 15° | 468 mm | 323 mm | 500, 450, 400, 350, 300, 250 |
| 22.5° | 355 mm | 248 mm | 400, 350, 300, 250, 200 |

![M04 side views](m04.svg)

[Compare M03 at the same angles](m03.svg). Its predicted RGB limit at 0° is 840 mm. Use the export matching the installed camera.

## Reproduce the predictions

Run from the repository root with a sibling checkout of [osgar-apps](https://github.com/robotika/osgar-apps/tree/master/matty/calibration) or substitute a local OAK calibration export.

```sh
uv run simulations/camera_geometry.py ../osgar-apps/matty/calibration/m04-oak-calibration.json --svg m04-trial.svg
uv run python -m unittest discover -s simulations
```

- Replace the nominal 290 mm lens height with the measured value using `--height`. It comes from the 130 mm joint height plus the 160 mm nominal housing offset. The housing reference is only an approximation to the optical centre.
- Set `--pitch` to the measured starting angle in degrees down from horizontal. The remaining rows advance by one [holder tooth](../hardware/matty/camera-holder/README.md) each. Check cable clearance before changing settings.
- For the [bumper-based worksheet](../hardware/matty/geometry.md), use `--setback` with the measured distance from the lens plumb line to the bumper. This shifts tape coordinates. A negative limit is behind tape zero.
- Add `--edge FORWARD HEIGHT` for each opaque obstruction. Both dimensions are in mm from the floor point below the lens, even with a setback. For example, `--edge 60 230 --edge 130 100` models a lid corner and an opaque bumper. These are illustrative dimensions. Compare with and without the bumper edge if it is transparent.

## What to check in the images

The pinhole model uses the last pixel row, vertical focal length and principal point. It assumes the full RGB frame is scaled without cropping and uses the queried 640 × 400 left intrinsics. It ignores distortion, rectification changes, camera offsets and chassis motion. For a lower ray at angle a below horizontal, the ground distance is h / tan(a). Each opaque edge at (x, z) imposes a minimum distance of x h / (h − z).

The marks bracket each predicted floor limit by 50 mm around the nearest 50 mm mark. Check the visible tape first. The top of an apple may remain visible after its contact point disappears. Record full RGB visibility, partial visibility and valid depth separately. The left image boundary alone cannot predict stereo matching or minimum range. With unaligned streams, inspect the apple separately in each image.

## Record one pitch setting

From the `osgar-apps` root, check that `OSGAR_LOGS_PREFIX` matches the robot and its installed camera (for example, `m04-`). The default configuration drives forward. Override speed and centre steering for the stationary test.

```sh
uv run --locked python -m osgar.record matty/config/matty-go-cam.json \
  --duration 60 --params app.max_speed=0 app.steering_deg=0 app.timeout=60
```

The example allows up to a minute per pitch, including startup and the two-second pause. The default app timeout is only 12 seconds. Leave `app.dist` nonzero so the app stays in its command loop. Allow room for the joint to centre. STOP or either bumper ends the run early. Save the robot ID, measured pitch and log timestamp for each mark.
