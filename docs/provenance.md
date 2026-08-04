# CAD provenance

This record separates Avea designs from external geometry. Classification is
based on the supplied source folders, embedded CAD metadata, repository-owner
representations, upstream comparison, and the 2026-08-04 license audit.

| Current-tree scope | Classification | License |
| --- | --- | --- |
| Files in `hardware/provenance.json` | Avea Robotics original | CERN-OHL-P-2.0 |
| Three Feetech/ZED Mini files in `third-party/inventory.json` | XLeRobot-derived, modified by Avea Robotics | Apache-2.0 |
| i2RT/YAM CAD and Avea's PiperX D405 derivative | Withheld; public source found, CAD license not found | Not established |
| PiperX D435i mount | Withheld; exact public Drive not recorded | Not established |
| Vendor CAD | External and link-only; no binaries retained | Vendor terms |

The Avea inventory covers the in-house DYNAMIXEL base, yaw, and camera mounts,
plus the Feetech ZED X Mini camera bar. The repository owner identified the
other Feetech base, yaw, and ZED Mini mount as XLeRobot-derived. Exporter names
such as Autodesk and Onshape identify tools, not design ownership.

Every current STEP/STP/STL file must appear exactly once in
`hardware/provenance.json` or `third-party/inventory.json`; validation enforces
this. Record any newly discovered external geometry in the third-party inventory
before release.
