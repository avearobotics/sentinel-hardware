# Imported source record

These draft Feetech `STS3215-C018` / ZED Mini STEP files were imported from the
customer-facing immersive-neck Drive folder on 2026-07-28. The repository owner
identified XLeRobot's
[`Gimbal_mesh_all_d435.stl`](https://github.com/Vector-Wangel/XLeRobot/blob/main/hardware/camera_connector/Gimbal_mesh_all_d435.stl)
as their source. Matching editable parts are in
[`hardware/step/RGBD_Gimbal`](https://github.com/Vector-Wangel/XLeRobot/tree/main/hardware/step/RGBD_Gimbal).
The files remain Apache-2.0 and are listed in `third-party/inventory.json`.

| Original file | Repository file | Original SHA-256 | Public SHA-256 |
| --- | --- | --- | --- |
| `Gimbal_Base.stp` | `motors/feetech-sts3215-c018/common/step/gimbal-base.step` | `085e47e6043cf345b9cae1b978e974d49b963804b7499dfb5cd61ad966fde972` | `fe25a63f29df36f7937d3d824c40c4714786220b1aafc0c3e4c8c7623118923a` |
| `Gimbal_Yaw.stp` | `motors/feetech-sts3215-c018/common/step/gimbal-yaw.step` | `5325802e7303976ac8c594b1495a515bda8d96b0666b1a190a8ac233289decef` | `b2459bc55eb5bdd2b3db4e53e37a10576ff19685c9a55d29898b76b8a0d8d889` |
| `zed_xlerobot_mount.stp` | `motors/feetech-sts3215-c018/cameras/zed-mini/step/zed-mini-xlerobot-mount.step` | `067226904fab4dc234811216a0596ebe095df0aa64d19da1d89ce8a351e3d4bf` | `4021f7785dab52cfc83323545edc75cdc23c57616ebdee00fecdc7f17f467e73` |

## Public-release modifications

Filenames and public metadata were normalized. The imported STEP `DATA` sections
were not changed. Exact changes made before import are unknown.

## 2026-07-29 import

Additional custom mounts came from the supplied `Immersive Neck` folder:

- DYNAMIXEL shared base and yaw mounts;
- DYNAMIXEL camera mounts for ZED X Mini, ZED Mini, and RealSense D435i; and
- Feetech camera mount for ZED X Mini.

Identical shared files were stored once. Camera and servo reference models were
excluded because they are not custom fabrication parts. STEP headers were
normalized without changing `DATA` sections.
