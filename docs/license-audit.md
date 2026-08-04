# Public-release license audit

Audit date: 2026-08-04.

## Scope

The audit covered every tracked STEP, STP, STL, Parasolid, manifest, notice,
README, workflow, and script. Checks included source-folder mapping, hashes,
embedded metadata, private paths, email addresses, external product names,
upstream CAD comparison, license scope, and current official vendor sources and
terms.

## Resolved findings

- Four vendor STEP binaries with no documented redistribution grant were removed.
  Official source links remain in `reference/vendor/README.md`.
- Three supplied Feetech/ZED Mini files were identified as XLeRobot-derived.
  They now retain XLeRobot attribution, Apache-2.0 identifiers, modification
  notices, a full license copy, and machine-readable inventory entries.
- The CERN-OHL-P-2.0 scope now applies only to Avea-authored source. The mixed
  immersive-neck manifest declares both CERN-OHL-P-2.0 and Apache-2.0.
- Non-vendor supplied designs are provisionally recorded as Avea Robotics work
  based on the repository owner's statement and no external source match.
- No actionable email address, private workstation path, credential, or file
  over GitHub's 100 MiB limit was found in the current tree.
- Validation now rejects undocumented external STEP files and incomplete
  third-party inventory records.

## Remaining owner action

The removed vendor binaries remain in earlier Git history until the repository
owner approves a coordinated history rewrite. Rewriting public history changes
commit IDs and can disrupt pull requests and existing clones; it must not be
done as a routine pull request.

The design owner should confirm the grouped Avea classifications in
`docs/provenance.md` before the first tagged release.

This repository audit documents available evidence and license hygiene. It is
not legal advice and does not evaluate patents, contracts, contributor
employment agreements, or unrecorded sources.
