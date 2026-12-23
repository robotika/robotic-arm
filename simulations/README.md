# First model — two links in a vertical plane

Measure angles in radians. Let the shoulder angle q1 start at the forward horizontal and the elbow angle q2 be relative to the upper link. Positive rotation lifts a forward-pointing link. With the shoulder at the origin, x forward and z up, the wrist position is

```text
x = L1 cos(q1) + L2 cos(q1 + q2)
z = L1 sin(q1) + L2 sin(q1 + q2)
```

With two 120 mm links, the straight arm should end at (240, 0) mm. Bending just the elbow up by 90° should give (120, 120) mm.

Next, sweep the joint limits, add the tool offset and mark which poses clear the chassis and basket. Compare the straight-arm load with the [worked example](../docs/physics.md).
