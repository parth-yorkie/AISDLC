# Per-task artifacts

Create one folder per delivery task under this directory.

**Do not** commit secrets or large binaries; use `attachments/` for exports the user provides.

The agent initializes `meta.yaml` on first intake and updates it at each phase boundary.