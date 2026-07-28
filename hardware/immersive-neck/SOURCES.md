# Imported source record

The initial STEP exports were imported from the customer-facing immersive-neck
Google Drive folder on 2026-07-28.

They are organized as draft Feetech `STS3215-C018` / ZED Mini files pending
native Fusion 360 source, manufacturing exports, and physical release
verification.

| Original file | Repository file | Original SHA-256 | Public SHA-256 |
| --- | --- | --- | --- |
| `Gimbal_Base.stp` | `motors/feetech-sts3215-c018/common/step/gimbal-base.step` | `085e47e6043cf345b9cae1b978e974d49b963804b7499dfb5cd61ad966fde972` | `b91d12dd0eb3f88e849bccf54a91f9a9d82c67a1545dc378de6a81b15ae04ff5` |
| `Gimbal_Yaw.stp` | `motors/feetech-sts3215-c018/common/step/gimbal-yaw.step` | `5325802e7303976ac8c594b1495a515bda8d96b0666b1a190a8ac233289decef` | `2fabff023669b83e6b32f4a28077da8d22c2440b9f4d1f9afd238d3d955bf11e` |
| `zed_xlerobot_mount.stp` | `motors/feetech-sts3215-c018/cameras/zed-mini/step/zed-mini-xlerobot-mount.step` | `067226904fab4dc234811216a0596ebe095df0aa64d19da1d89ce8a351e3d4bf` | `651983f4fc232213e55bf4d3de71f23cbf930de9926803ccf685d9aa141a47f8` |

## Public-release modifications

- Replaced the STEP author and organization fields with `Avea Robotics`.
- Normalized repository filenames and matching STEP `FILE_NAME` values.
- Added SPDX, source-location, and modification notices.
- Left every STEP `DATA` section byte-for-byte unchanged.
