# Recommended GitHub settings

Apply these settings when the repository is made public:

| Setting | Recommendation |
| --- | --- |
| Visibility | Public |
| Default branch | `main` |
| Issues | Enabled |
| Projects | Disabled initially |
| Wiki | Disabled; keep instructions versioned in the repository |
| Discussions | Disabled initially; enable when there is an owner for support |
| Merge commits | Disabled |
| Rebase merges | Disabled |
| Squash merges | Enabled |
| Delete head branches | Enabled |
| Private vulnerability reporting | Enabled |
| Git LFS | Disabled initially; current audited files are below 2 MiB |

Protect `main` with a repository ruleset that blocks force pushes and deletion,
requires pull requests, dismisses stale approvals, and requires one approval.

Suggested topics:

`sentinel`, `robotics`, `open-hardware`, `cad`, `3d-printing`,
`teleoperation`, `immersive-teleoperation`
