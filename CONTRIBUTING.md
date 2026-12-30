# How we work

1. Take an issue and assign it to yourself.
2. Create a branch from fresh `main`: `feature/<issue>-<topic>`, `fix/<issue>-<topic>` or `docs/<topic>`.
3. Make small commits: `feat: ...`, `fix: ...`, `docs: ...`, `test: ...`, `chore: ...`.
4. Open a pull request with `Closes #<issue>`. Direct pushes to `main` are blocked.
5. Merge when CI is green and the review is finished. We only squash.
