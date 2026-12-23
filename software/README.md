# Proposed OSGAR interface

Start with teleoperation and a simulated arm driver. Use the same bus channels for a hardware driver later. These names are project proposals.

| Channel | Data |
|---|---|
| arm_cmd | Target joint angles in radians, gripper gap in mm |
| arm_state | Measured angles and gap in the same order and units, unavailable readings marked null |
| arm_status | Supply voltage in V, current in A, temperatures in °C and fault codes |
| trial_result | Trial ID, terrain, outcome and failure description |

Define joint order, zero angles and signs in the build configuration. Log base pose, camera frames and arm messages together. Replay logs offline to see whether a miss started with parking, perception or motion. Keep travel limits and command timeout handling in the hardware controller.
