# Contributing

Thanks for helping improve Sentinel hardware.

## Before opening a change

- Open an issue for a new assembly or a compatibility change.
- Confirm that Avea Robotics owns the design or has permission to redistribute
  every included source and export file.
- Do not include customer data, credentials, private URLs, confidential project
  names, personal workstation paths, or vendor CAD that cannot be redistributed.
- Keep one pull request focused on one assembly and one logical revision.

## Required design artifacts

A fabrication change should include:

1. Editable native CAD source, when available.
2. A neutral STEP export.
3. Fabrication output such as STL or 3MF when the part is intended for printing.
4. An updated bill of materials when components or quantities change.
5. Updated assembly instructions, images, or drawings.
6. An updated `manifest.json`.
7. Verification notes covering fit, motion, and the fabrication process used.

Use descriptive, lowercase, kebab-case filenames. Include units in drawings and
the assembly README; do not encode units only in the filename.

For Fusion 360 designs, include the editable archive (`.f3d` or `.f3z`) plus a
STEP export. Do not publish share links as a substitute for versioned source
files.

## Validate locally

Run:

```bash
python3 scripts/validate_repo.py
```

Warnings should be reviewed. Errors must be resolved before merge.

## Pull requests

Explain what changed, why it changed, which variants are affected, and how the
result was verified. Add before-and-after renders or photographs for geometry
changes when possible.
