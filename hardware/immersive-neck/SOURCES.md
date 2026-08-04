# Imported source record

These draft Feetech `STS3215-C018` / ZED Mini STEP files were imported from the
customer-facing immersive-neck Drive folder on 2026-07-28. Their matching
XLeRobot part names and assembly structure identify them as XLeRobot-derived;
they remain under Apache-2.0 and are recorded in `third-party/inventory.json`.

| Original file | Repository file | Original SHA-256 | Public SHA-256 |
| --- | --- | --- | --- |
| `Gimbal_Base.stp` | `motors/feetech-sts3215-c018/common/step/gimbal-base.step` | `085e47e6043cf345b9cae1b978e974d49b963804b7499dfb5cd61ad966fde972` | `cf0ebea00165b783e49ece28de3ab20692bec85e0cbf261d3c38b6d34cccf057` |
| `Gimbal_Yaw.stp` | `motors/feetech-sts3215-c018/common/step/gimbal-yaw.step` | `5325802e7303976ac8c594b1495a515bda8d96b0666b1a190a8ac233289decef` | `fd1044a1aeab174d25e15f710313ad6323caabb49c1b4d631492fcf6fb21e711` |
| `zed_xlerobot_mount.stp` | `motors/feetech-sts3215-c018/cameras/zed-mini/step/zed-mini-xlerobot-mount.step` | `067226904fab4dc234811216a0596ebe095df0aa64d19da1d89ce8a351e3d4bf` | `cf5680be5ac4e5c5ba46ec393c02c363b482a36c73a61951cae346d0c940b937` |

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
