# Contributing

## Before you start

- Open an issue for a new assembly or compatibility change.
- Confirm that every file is owned by Avea Robotics or may be redistributed.
- Remove customer data, credentials, private paths, and confidential names.
- Keep each pull request to one assembly and revision.

## Required files

- Add a STEP file for each design.
- Add a tested STL for each printable part.
- Do not add F3D, F3Z, 3MF, or other CAD formats.
- Use descriptive, lowercase, kebab-case filenames.
- Update the assembly README and `manifest.json`.
- Record units, material, print settings, fit checks, and motion checks.

Run:

```bash
python3 scripts/validate_repo.py
```

Resolve errors and review warnings before opening a pull request. In the pull
request, name the affected variants and include verification evidence.
