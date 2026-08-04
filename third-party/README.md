# Third-party inventory

Audit date: 2026-08-04. Machine-readable file coverage is in
[`inventory.json`](inventory.json).

## Included material

| Material | Repository files | Upstream | License | Avea changes |
| --- | --- | --- | --- | --- |
| XLeRobot RGBD gimbal geometry | Three Feetech/ZED Mini STEP files listed in `inventory.json` | [Vector-Wangel/XLeRobot](https://github.com/Vector-Wangel/XLeRobot), introduced at `56180d9aafd43bbe0e7f766de1246539f0ae31c5` | [Apache-2.0](xlerobot/LICENSE) | Supplied re-exports were renamed and public metadata was normalized; the ZED Mini assembly adds a mount. Exact earlier geometry changes are unknown. |

The XLeRobot classification is conservative: matching part names and assembly
structure identify the supplied files as upstream-derived even though their
exports differ from the current upstream hashes.
XLeRobot credits Gaotian/Vector Wang as its creator and Lixing Zhang for
hardware design improvements; the cited gimbal commit was authored by LixZhang.

## Vendor models not included

Download availability alone does not grant redistribution rights. These models
are intentionally link-only:

| Vendor model | Official source | Redistribution finding |
| --- | --- | --- |
| RealSense D435i | [RealSense CAD files](https://dev.realsenseai.com/docs/cad-files/) | Current [terms of use](https://www.realsenseai.com/terms-of-use/) prohibit copying or distribution without prior written consent unless separate terms apply. |
| ROBOTIS XC330-T288-T | [XC330 drawings](https://emanual.robotis.com/docs/en/dxl/x/xc330-t288/) | Official STEP download found; no explicit CAD redistribution license found. |
| Feetech STS3215 | [Product specification](https://www.feetechrc.com/Data/feetechrc/upload/file/20200611/6372749961523760249976542.pdf) | No official CAD source or redistribution license found. |
| Stereolabs ZED X Mini | [Product CAD](https://store.stereolabs.com/products/zed-x-mini-stereo-camera) | Official STEP/STL download found; no explicit CAD redistribution license found. |

Do not add these binaries unless the applicable license or written permission is
recorded here. Product and company names are used only to describe compatibility.
