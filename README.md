# Sentinel Hardware

[![License: CERN-OHL-P-2.0](https://img.shields.io/badge/license-CERN--OHL--P--2.0-2f80c9.svg)](LICENSE)
[![Validation](https://github.com/avearobotics/sentinel-hardware/actions/workflows/validate.yml/badge.svg)](https://github.com/avearobotics/sentinel-hardware/actions/workflows/validate.yml)

Public STEP models and STL meshes for Sentinel-compatible hardware.

## Catalog

| Assembly | Variants | Status |
| --- | --- | --- |
| [Immersive neck](hardware/immersive-neck/README.md) | Motor and camera | Draft STEP/STL files |
| [Wrist camera](hardware/wrist-camera/README.md) | Arm, gripper, and camera | Draft STEP/STL files |
| [YAM arm](hardware/yam-arm/README.md) | Assembly, gripper, and accessories | Draft STEP/STL files |

Choose the exact variant and check its status before fabrication. Use tagged
[releases](https://github.com/avearobotics/sentinel-hardware/releases) for
released designs; files on `main` may be drafts.

## File layout

Each variant uses:

- `step/` for solid CAD that can be edited or exchanged; and
- `stl/` for print meshes.

Do not add other CAD formats under `hardware/`. Original source and vendor
geometry may live under [`reference/`](reference/README.md) when clearly
separated from fabrication files. Update the assembly `manifest.json` whenever
files change. See the [file-format policy](docs/file-format-policy.md).

## Contributing

Place files under the matching assembly and variant, update its README and
manifest, then run:

```bash
python3 scripts/validate_repo.py
```

See [CONTRIBUTING.md](CONTRIBUTING.md) for the checklist.

## Safety and license

Power moving hardware off during installation. Test motion without a valuable
payload and keep a power disconnect accessible.

Report confidential risks through
[private vulnerability reporting](https://github.com/avearobotics/sentinel-hardware/security/advisories/new).
Files are licensed under [CERN-OHL-P-2.0](LICENSE) unless noted otherwise.
