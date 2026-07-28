# Sentinel wrist camera mounts

Arm-mounted camera hardware for close, task-oriented views during Sentinel
teleoperation and data collection.

Choose the robot arm:

| Arm | Files |
| --- | --- |
| [YAM](arms/yam/README.md) | Awaiting Fusion 360 source and exports |
| [Piper](arms/piper/README.md) | Awaiting Fusion 360 source and exports |

## Adding a mount

Keep each arm's editable Fusion 360 design, STEP export, tested STL/3MF file,
drawings, BOM, and install notes in its own directory. If multiple cameras are
supported on one arm, add a `cameras/<camera>/` level beneath that arm instead of
mixing incompatible mounts.

Document the camera model, mounting hardware, cable routing, arm clearances, and
the robot poses used to verify collision-free operation.
