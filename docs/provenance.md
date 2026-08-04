# CAD provenance

This record separates Avea designs from external geometry. Classification is
based on the supplied source folders, embedded CAD metadata, repository-owner
representations, upstream comparison, and the 2026-08-04 license audit.

| Scope | Classification | License |
| --- | --- | --- |
| `hardware/immersive-neck/` except the three files below | Avea Robotics original | CERN-OHL-P-2.0 |
| Three Feetech/ZED Mini files in `third-party/inventory.json` | XLeRobot-derived, modified by Avea Robotics | Apache-2.0 |
| `hardware/wrist-camera/` | Avea Robotics original | CERN-OHL-P-2.0 |
| `hardware/yam-arm/` | Avea Robotics original | CERN-OHL-P-2.0 |
| `reference/yam-arm/` | Avea Robotics original source; not a fabrication release | CERN-OHL-P-2.0 |
| Vendor CAD | External and link-only; no binaries retained | Vendor terms |

The Avea classification is based on the repository owner's statement that the
supplied non-vendor designs were created for Avea Robotics, plus the absence of
an external source match in this audit. Confirm the grouped classification with
the design owner before the first tagged release. Exporter names such as
Autodesk, Onshape, and Siemens identify tools, not design ownership.

If any Avea-classified file contains geometry copied from another project,
remove it from release immediately and add the upstream owner, URL, revision,
license, affected paths, retained notices, and modification history to
`third-party/inventory.json`.
