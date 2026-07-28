# Sentinel immersive neck camera

A two-axis camera mount that follows the operator's head during Sentinel
teleoperation.

Select the motor system first, then the camera. A complete build uses the shared
parts for that motor system plus the camera-specific mount from the matching
directory.

## Motor systems

### ROBOTIS DYNAMIXEL

- 2 × `XC330-T288-T` servos
- Camera options: ZED X Mini, Intel RealSense D435i, or ZED Mini
- [Browse DYNAMIXEL variants](motors/dynamixel-xc330-t288-t/README.md)

### Feetech

- 2 × `STS3215-C018` servos
- Camera options: ZED X Mini, Intel RealSense D435i, or ZED Mini
- [Browse Feetech variants](motors/feetech-sts3215-c018/README.md)

## Compatibility and file status

| Motor | Camera | Files |
| --- | --- | --- |
| DYNAMIXEL XC330-T288-T | ZED X Mini | Awaiting Fusion 360 export |
| DYNAMIXEL XC330-T288-T | RealSense D435i | Awaiting Fusion 360 export |
| DYNAMIXEL XC330-T288-T | ZED Mini | Awaiting Fusion 360 export |
| Feetech STS3215-C018 | ZED X Mini | Awaiting Fusion 360 export |
| Feetech STS3215-C018 | RealSense D435i | Awaiting Fusion 360 export |
| Feetech STS3215-C018 | ZED Mini | Draft STEP files available |

## Using the files

1. Open the directory for your motor system.
2. Take the motor-system parts from its `common/` directory.
3. Add the camera mount from `cameras/<camera>/`.
4. Check the manifest before fabrication. `draft` means the files are available
   for review but have not yet passed the release gate.
5. Test the assembled yaw and pitch motion without a camera installed.

The existing Drive files were imported as the Feetech/ZED Mini draft:

- `gimbal-base.step`
- `gimbal-yaw.step`
- `zed-mini-xlerobot-mount.step`

The STEP headers identify Avea Robotics as the author and organization. Native
Fusion 360 source, print files, drawings, and a complete BOM can be added beside
these neutral exports as they become available.

## Safety

Calibrate and test the neck without a camera installed. Incorrect motor IDs,
limits, directions, or parts can drive the mount into its stops and damage the
motors, camera, cables, or nearby people.

Use a stable base, a regulated motor supply, and an accessible power disconnect.
Verify cable slack across the full calibrated range before installing the camera.

For runtime setup and calibration, see the
[Sentinel immersive-neck documentation](https://docs.avearobotics.com/hardware/immersive-neck).
