# Sentinel immersive neck camera

A two-axis camera mount for Sentinel teleoperation. Choose the motor, then the
camera. Each build combines that motor's `common/` parts with one camera mount.

## Variants

| Motor | Camera | Files |
| --- | --- | --- |
| [DYNAMIXEL XC330-T288-T](motors/dynamixel-xc330-t288-t/README.md) | ZED X Mini | Draft STEP + STL |
| DYNAMIXEL XC330-T288-T | RealSense D435i | Draft STEP + STL |
| DYNAMIXEL XC330-T288-T | ZED Mini | Draft STEP + STL |
| [Feetech STS3215-C018](motors/feetech-sts3215-c018/README.md) | ZED X Mini | Draft STEP + partial STL |
| Feetech STS3215-C018 | RealSense D435i | Missing |
| Feetech STS3215-C018 | ZED Mini | Draft STEP only |

## Use

Check `manifest.json`, select one variant, and combine its shared and
camera-specific files. A draft may be incomplete and has not passed physical
verification.

## Safety

Use a stable base, regulated power, and an accessible disconnect. Test motor
IDs, limits, direction, clearance, and cable slack without a camera installed.

See the [setup documentation](https://docs.avearobotics.com/hardware/immersive-neck).
