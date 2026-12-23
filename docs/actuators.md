# Choosing an actuator

Start with the [holding torque](physics.md) at the most demanding pose. Estimate the speed too. A 90° lift in 2 seconds requires an average of 45°/s at the joint. Peak speed will be higher if the arm starts and stops smoothly.

Compare torque and speed at the same operating point and supply voltage. Record continuous torque, peak duration, current, gearbox backlash, actuator mass and price. If only stall torque and no-load speed are available, sustained performance is still unknown.

Add each candidate's mass to the model and recalculate the load on upstream joints before choosing a motor.
