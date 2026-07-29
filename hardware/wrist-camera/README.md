# Sentinel wrist camera mounts

Arm-mounted cameras for Sentinel teleoperation and data collection.

| Arm | Configuration | Files |
| --- | --- | --- |
| [PiperX](arms/piper/README.md) | RealSense D405 | Draft STEP + STL |
| PiperX | RealSense D435i | Draft STEP + STL |
| [YAM](arms/yam/README.md) | Crank-shaft gripper + D405 | Draft STL only |
| YAM | Linear-gear gripper + D405 | Draft STEP only |

## Adding a mount

Add STEP files to `step/` and tested STL files to `stl/`. For multiple cameras,
use `cameras/<camera>/`. Document the camera, fasteners, print settings, cable
routing, clearances, and tested poses.

Only custom camera mounts are published. Full arm assemblies, vendor models,
archives, and unrelated YAM accessories are excluded.

See [SOURCES.md](SOURCES.md) for import decisions.
