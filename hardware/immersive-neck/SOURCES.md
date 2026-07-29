# Imported source record

These draft Feetech `STS3215-C018` / ZED Mini STEP files were imported from the
customer-facing immersive-neck Drive folder on 2026-07-28.

| Original file | Repository file | Original SHA-256 | Public SHA-256 |
| --- | --- | --- | --- |
| `Gimbal_Base.stp` | `motors/feetech-sts3215-c018/common/step/gimbal-base.step` | `085e47e6043cf345b9cae1b978e974d49b963804b7499dfb5cd61ad966fde972` | `b91d12dd0eb3f88e849bccf54a91f9a9d82c67a1545dc378de6a81b15ae04ff5` |
| `Gimbal_Yaw.stp` | `motors/feetech-sts3215-c018/common/step/gimbal-yaw.step` | `5325802e7303976ac8c594b1495a515bda8d96b0666b1a190a8ac233289decef` | `2fabff023669b83e6b32f4a28077da8d22c2440b9f4d1f9afd238d3d955bf11e` |
| `zed_xlerobot_mount.stp` | `motors/feetech-sts3215-c018/cameras/zed-mini/step/zed-mini-xlerobot-mount.step` | `067226904fab4dc234811216a0596ebe095df0aa64d19da1d89ce8a351e3d4bf` | `651983f4fc232213e55bf4d3de71f23cbf930de9926803ccf685d9aa141a47f8` |

## Public-release modifications

Author, organization, filenames, and license notices were normalized for public
release. STEP `DATA` sections were not changed.

## 2026-07-29 import

Additional custom mounts came from the supplied `Immersive Neck` folder:

- DYNAMIXEL shared base and yaw mounts;
- DYNAMIXEL camera mounts for ZED X Mini, ZED Mini, and RealSense D435i; and
- Feetech camera mount for ZED X Mini.

Identical shared files were stored once. Camera and servo reference models were
excluded because they are not custom fabrication parts. STEP headers were
normalized without changing `DATA` sections.
