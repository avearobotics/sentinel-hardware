# File-format policy

Organize files by assembly and variant, not by extension. A customer should be
able to select a supported configuration before choosing a file to download.

## Preferred files

For each custom part, provide as many of these as apply:

| Kind | Preferred format | Purpose |
| --- | --- | --- |
| Editable source | Native CAD format | Modify the original design |
| Neutral model | STEP (`.step` or `.stp`) | Exchange geometry between CAD tools |
| Print file | 3MF and/or STL | Fabricate the tested orientation and geometry |
| Drawing | PDF plus DXF where applicable | Record dimensions, tolerances, and units |
| Bill of materials | CSV | Identify components, quantities, and suppliers |
| Preview | PNG or JPEG | Let customers identify the assembly before download |

Native source is important even when it requires proprietary software. A neutral
STEP export does not replace the editable design history.

## Naming

- Use lowercase kebab-case names.
- Include the part purpose, not an internal ticket or customer name.
- Record units, tolerances, material, print settings, and orientation in the
  README or drawing.
- Do not use `final`, `new`, or `latest` as revision identifiers. Releases and
  Git tags define versions.

## File sizes

Keep ordinary Git objects below 50 MiB. GitHub warns above 50 MiB and blocks
ordinary Git objects above 100 MiB.

The initial immersive-neck STEP files are small enough for ordinary Git, so this
repository does not start with Git LFS. If a future source file exceeds the
threshold, choose intentionally between:

- simplifying or exporting the design;
- publishing a generated bundle as a GitHub Release asset; or
- enabling Git LFS after reviewing organization storage, bandwidth, and archive
  settings.

Do not introduce Git LFS in an individual pull request without a repository-wide
decision.

## Public-release hygiene

Before adding a CAD export:

- inspect its metadata for personal usernames, email addresses, workstation
  paths, customer names, and internal project identifiers;
- verify Avea Robotics' ownership or redistribution permission;
- remove unused bodies, hidden customer geometry, and proprietary vendor models;
- verify the exported units and coordinate system;
- open the export in a second tool; and
- compare its dimensions with the tested part.

Do not place datasets, recordings, model weights, credentials, or customer
content in this repository.
