# Matty — can we see where the tool will land?

Matty is a small four-wheel-drive robot with a passive joint between the front and rear sections. The forward-facing camera and bumper share the front section. Before designing a lifting fork, find out whether the camera can see its tip and a small object on the ground together.

Start with one robot. Record its ID so we can repeat the test on another Matty. See the [Matty build diary and photos](https://robotika.cz/robots/matty-twins/) and the [front bumper photo](https://robotika.cz/robots/matty-twins/transparent-bumper.jpg).

## First experiment — manual camera pitch

Use [Martin Locker’s indexed OAK camera holder](camera-holder/README.md) to test the existing adjustment range.

1. Photograph the original holder from the side with a ruler in frame. Mark the original driving angle so it can be restored.
2. Move the holder one index at a time (7.5° per step). Check USB connector and cable clearance at each position.
3. Run the [floor visibility test](geometry.md) at the original angle and two downward settings. Keep the bumper free to move. Check the camera view with a cardboard tool in place.
4. Choose the smallest tilt that shows the tool tip and target together. If it also keeps the driving landmark visible, try one fixed setting. Otherwise mark separate driving and pickup positions. Consider a servo if we need to switch during a run.

If the bumper hides the target at every angle, try raising the camera or moving it forward before adding more tilt.

## What we can reuse

| Source | What it tells us |
|---|---|
| [OSGAR Matty driver](https://github.com/robotika/osgar/blob/master/osgar/platforms/matty.py) | The odometry model uses 320 mm between axles when straight. It publishes joint angle and front and rear bumper states. |
| [Matty protocol](https://github.com/robotika/matty/blob/master/esp/matty-v8.txt) and [firmware](https://github.com/robotika/matty/blob/master/esp/Robot/src/main.cpp) | Command `X` requests an ST servo position in the range 0–4095. The OSGAR driver needs a handler for this command. |
| [Servo configuration](https://github.com/robotika/matty/blob/master/esp/common/config.h) and [drive code](https://github.com/robotika/matty/blob/master/esp/Robot/src/robot.cpp) | The serial bus runs at 1 Mbit/s. Wheel IDs are 1–4, including ID 4 despite the protocol note suggesting it for accessories. |
| [OSGAR calibration tool](https://github.com/robotika/osgar-apps/blob/master/rerun-route/validate_calibration.py) | The `--mount-pitch` option takes degrees, positive down. Record the angle and lens position for each fixed setting. |

Before powering a tilt servo, verify the installed firmware, unused ID, supply voltage and available current on the actual robot. Check how a drive stop affects an accessory servo. The manual test needs no firmware changes.
