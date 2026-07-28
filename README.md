# Sentinel Hardware

[![License: CERN-OHL-P-2.0](https://img.shields.io/badge/license-CERN--OHL--P--2.0-2f80c9.svg)](LICENSE)
[![Validate hardware repository](https://github.com/avearobotics/sentinel-hardware/actions/workflows/validate.yml/badge.svg)](https://github.com/avearobotics/sentinel-hardware/actions/workflows/validate.yml)

Open hardware designs, neutral CAD exports, and manufacturing files for
Sentinel-compatible robot accessories.

This repository is organized around the physical assembly a customer wants to
build. Each assembly then narrows by the compatibility choice that matters:
motor and camera for the immersive neck, or robot arm for a wrist camera.

## Hardware catalog

| Assembly | Choose by | Purpose | Status |
| --- | --- | --- | --- |
| [Immersive neck camera](hardware/immersive-neck/README.md) | Motor → camera | Two-axis, head-tracked camera mount for immersive teleoperation | Draft files available |
| [Wrist camera](hardware/wrist-camera/README.md) | Robot arm | Camera mounts for arm-mounted task views | Awaiting CAD |

Hardware used for data collection or model training belongs here when it is a
physical assembly. Datasets, recordings, model weights, and customer data do
not belong in this repository.

## How to use this repository

1. Open the assembly from the catalog.
2. Select your exact motor, camera, or robot-arm combination.
3. Check the assembly compatibility table and release status.
4. For released designs, download the matching tagged
   [GitHub Release](https://github.com/avearobotics/sentinel-hardware/releases).
   Draft files can be reviewed directly on `main`.
5. Use native Fusion 360 files when modifying a design, STEP files when moving
   between CAD tools, and STL/3MF files only when they match the documented
   manufacturing process.
6. Read the assembly notes and verify fit, clearances, cable routing, and motion
   limits before installing a camera.

Do not mix files from different variants unless the assembly README explicitly
says they are compatible.

## Repository layout

```text
hardware/
├── immersive-neck/
│   └── motors/
│       ├── dynamixel-xc330-t288-t/
│       │   └── cameras/{zed-x-mini,realsense-d435i,zed-mini}/
│       └── feetech-sts3215-c018/
│           └── cameras/{zed-x-mini,realsense-d435i,zed-mini}/
└── wrist-camera/
    └── arms/{yam,piper}/
```

Every assembly has a human-readable `README.md` and a machine-readable
`manifest.json`. Within a variant, use:

- `source/` for editable native CAD such as Fusion 360 archives;
- `step/` for neutral CAD exchange files;
- `print/` for fabrication-ready STL or 3MF files;
- `drawings/` for dimensioned PDF or DXF files; and
- `bom/` for bills of materials.

See the [file-format policy](docs/file-format-policy.md) for naming, metadata,
and large-file guidance.

## Adding the remaining Fusion 360 designs

Export or download the editable Fusion 360 archive and place it in the matching
variant's `source/` directory. Add a STEP export and any tested STL/3MF files,
then update that assembly's manifest. Run:

```bash
python3 scripts/validate_repo.py
```

See [CONTRIBUTING.md](CONTRIBUTING.md) for the complete checklist.

## Safety

These designs may move motors, support cameras, and interact with people.
Power moving assemblies off while mounting hardware. Begin motion testing
without a camera installed and keep an accessible motor-power disconnect nearby.
Fabrication and use are at your own risk.

Report confidential safety or security concerns through
[GitHub private vulnerability reporting](https://github.com/avearobotics/sentinel-hardware/security/advisories/new).

## License

Unless a file states otherwise, the hardware design source and accompanying
documentation are licensed under the
[CERN Open Hardware Licence Version 2 – Permissive](LICENSE)
(`CERN-OHL-P-2.0`). See [NOTICE.md](NOTICE.md) for the source notice.
