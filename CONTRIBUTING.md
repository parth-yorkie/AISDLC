# Contributing

1. Phase behavior changes → edit `skills/<phase>/SKILL.md`, then mirror to `.cursor/skills/<phase>/SKILL.md`.
2. Artifact shape changes → update `artifacts/templates/` and note in `CONVENTIONS.md`.
3. New connector → document in `connectors/README.md`; reference from `sdlc-intake`.

Keep skills **host-agnostic**: no Cursor-only APIs in skill bodies unless guarded as optional.