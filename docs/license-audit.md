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
- An exact i2RT/YAM public Drive source was found. Its documentation limits MIT
  to the software library, so YAM CAD and Avea's PiperX D405 derivative were
  removed from the current tree pending a CAD license.
- PiperX D435i was also removed because its public Drive source is not recorded.
- The remaining Avea-authored CAD is enumerated in `hardware/provenance.json`.
- No actionable email address, private workstation path, credential, or file
  over GitHub's 100 MiB limit was found in the current tree.
- Validation rejects any STEP/STP/STL without exactly one first- or third-party
  provenance record.

## Remaining owner action

The removed vendor, wrist, and YAM binaries remain in earlier Git history until
the repository owner approves a coordinated history rewrite. Rewriting public
history changes commit IDs and can disrupt pull requests and existing clones;
it must not be done as a routine pull request.

Ask i2RT to add a license covering the public YAM CAD or provide written
redistribution permission. Record the exact PiperX D435i source before re-adding
that mount.

This repository audit documents available evidence and license hygiene. It is
not legal advice and does not evaluate patents, contracts, contributor
employment agreements, or unrecorded sources.
