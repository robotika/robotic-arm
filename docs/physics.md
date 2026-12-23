# What does the shoulder have to hold?

For a horizontal shoulder axis, add the gravity torques of all supported parts. In a side view, each contribution is mass in kg × 9.81 m/s² × horizontal distance in metres from the axis to that part's centre of mass. Distances on opposite sides have opposite signs.

| Example part | Mass (g) | Horizontal offset (mm) | Torque (N·m) |
|---|---:|---:|---:|
| Upper link | 80 | 60 | 0.047 |
| Elbow motor | 60 | 120 | 0.071 |
| Forearm | 60 | 180 | 0.106 |
| Gripper | 80 | 240 | 0.188 |
| Fruit | 100 | 270 | 0.265 |
| **Total** | **380** | | **0.677** |

Repeat for the elbow using only the parts it carries and distances measured from the elbow. Include brackets, cables and any wrist motor in the real model.

This estimates static holding torque. Acceleration adds load. Check continuous output at the intended voltage and thermal conditions. [ROBOTIS explains why stall torque is a momentary rating](https://emanual.robotis.com/docs/en/dxl/y/ym080-230-a051-rh/).
## Will the rover stay planted?

On level ground at rest, draw the polygon connecting the outer wheel or track contact points. The combined centre of mass of rover, battery, arm and object must project inside it for a positive tipping margin. For each horizontal coordinate use the sum of mass × coordinate divided by total mass. Check forward and sideways reaches. Record the smallest distance to an edge. Slopes, braking and arm acceleration require separate checks.
