# Release process

Release each assembly with its own tag, such as `immersive-neck-v1.0.0`.

## Release gate

- [ ] Ownership and redistribution rights are confirmed.
- [ ] STEP metadata is public-safe and licensed.
- [ ] Every released part has matching STEP and tested STL files.
- [ ] The manifest and README are current.
- [ ] Units, materials, print settings, fit, and motion checks are documented.
- [ ] A physical build passed verification.
- [ ] `python3 scripts/validate_repo.py` passes.
- [ ] Release notes list compatibility and limitations.

Use patch versions for documentation-only changes, minor versions for
backward-compatible additions, and major versions for incompatible geometry.
Never move a published tag.
