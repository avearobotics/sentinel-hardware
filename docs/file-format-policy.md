# File-format policy

Organize files by assembly and variant. The `hardware/` catalog accepts only:

| Directory | Format | Use |
| --- | --- | --- |
| `step/` | `.step` or `.stp` | Editable solid CAD and exchange |
| `stl/` | `.stl` | Tested print mesh |

Unsupported Avea source may be stored under `reference/`. Vendor geometry stays
outside the repository unless an explicit license permits redistribution;
`reference/vendor/` records official download links.

## Naming and documentation

- Use lowercase kebab-case names that describe the part.
- Do not use `final`, `new`, or `latest`; Git tags define revisions.
- Record units, tolerances, material, orientation, and print settings in the
  variant README.

## Public-file checks

Before committing:

- confirm ownership or redistribution permission;
- remove customer geometry, private paths, emails, and internal names;
- remove unlicensed vendor models;
- verify units, coordinates, and dimensions in another CAD tool; and
- confirm that each STL matches its STEP model and tested print.

Avea STEP headers must name `Avea Robotics` and include
`SPDX-License-Identifier: CERN-OHL-P-2.0`. Third-party STEP headers must retain
upstream ownership, use the upstream license, state Avea's modifications, and be
listed in `third-party/inventory.json`.

Keep files below 50 MiB when practical. GitHub blocks ordinary files above
100 MiB. Do not enable Git LFS without a repository-wide decision.
