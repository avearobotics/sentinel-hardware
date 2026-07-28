# Release process

Release each hardware assembly independently with tags such as
`immersive-neck-v1.0.0`.

## Release gate

- [ ] The repository has an explicit open-hardware license.
- [ ] Every source file is owned by Avea Robotics or has documented
      redistribution permission.
- [ ] CAD metadata has been reviewed and sanitized for public release.
- [ ] The assembly manifest names every supported variant and file.
- [ ] Editable source, neutral exports, and manufacturing files agree.
- [ ] Bills of materials include quantities and unambiguous part identifiers.
- [ ] Build and assembly instructions include units, materials, and tool needs.
- [ ] Moving assemblies were tested first without valuable payloads installed.
- [ ] A physical build of every released variant has passed the documented
      verification procedure.
- [ ] `python3 scripts/validate_repo.py` passes.
- [ ] Release notes identify compatibility changes and known limitations.

## Versioning

- Patch: documentation, metadata, or manufacturing clarification with unchanged
  fit and compatibility.
- Minor: backward-compatible new part or supported variant.
- Major: geometry or interface change that may require reprinting, a different
  bill of materials, or changed assembly instructions.

Never move a tag after publication. Publish a new version instead.
