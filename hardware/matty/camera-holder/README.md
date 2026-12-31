# Matty's indexed OAK camera holder

**Martin Locker**, creator of Matty, designed the camera holder and gave us permission to share and adapt his design. Thank you, Martin!

[Download the original STEP assembly](original/OAK-holder.STEP) (8.6 MiB). This is the unchanged SolidWorks 2024 export Martin supplied. It includes an OAK-D Pro 2 model and a mounting plate for reference. Keep future variants separate from the original.

## Manual pitch adjustment

The mating teeth around the pivot let us compare repeatable pitch settings before adding a motor. One step changes pitch by 7.5°. Mark the driving position, release the clamp enough to disengage the teeth, reposition the camera and fully seat the teeth before tightening.

| Feature | Nominal CAD measurement |
|---|---:|
| Pivot above the mounting plate | 60 mm |
| Pivot bore diameter | 4.2 mm |
| Upright mounting hole spacing, centre to centre | 40 mm |
| Indexing face diameter | 16 mm |

In the STEP assembly, rotating the camera end piece around the Y axis by 7.5°, 15° or 22.5° aligned the teeth. At 10° and 20° the teeth overlapped. The modelled cable intersected the plate at +22.5° about CAD Y. Check the actual cable routing and connector clearance on the robot before trying a third step. CAD rotation signs and the measured downward pitch use different reference frames.

## Towards powered pitch

Use the [floor visibility test](../geometry.md) to find the required travel. If the camera needs to move during a run, retain the footprint and pivot axis and replace the toothed interface with a smooth supported pivot. Measure cable resistance and the torque needed to hold the camera before choosing a servo.
