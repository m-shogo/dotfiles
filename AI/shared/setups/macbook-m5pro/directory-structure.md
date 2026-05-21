# Directory structure

## Home

```text
/Users/m-shogo
├── Developer
└── AI
```

## Developer

```text
/Users/m-shogo/Developer
├── personal
├── work
├── learning
├── experiments
└── _archive
```

Use `Developer` for real Git repositories.

## AI

```text
/Users/m-shogo/AI
├── codex
├── claude-code
├── shared
├── outputs
└── archive
```

Use `AI` for AI-assisted notes, prompts, setup records, and generated artifacts.

## File placement rules

```text
Desktop
→ Temporary working surface only. Do not leave durable project files there.

~/Developer
→ Real Git repositories and source code.

Git repository work
→ Project-owned generated files go inside that repository, following its existing structure.

~/AI/outputs
→ Temporary, cross-project, or not-yet-owned generated images, screenshots, docs, exports, and other artifacts.

~/AI/shared
→ Reusable knowledge, setup notes, prompts, playbooks, checklists, and references.

~/AI/archive
→ Files that should be kept but are no longer active.

~/Downloads/_inbox
→ Files whose final destination is not decided yet.

~/Downloads/_installers
→ Temporary app installers, dmg, pkg, and zip files.

~/Downloads/_screenshots
→ Temporary screenshots that are not AI project outputs.

~/Downloads/_exports
→ Temporary exports before sorting.
```

Never put client data, private images, PDFs, CSVs, exports, or generated outputs into dotfiles.


## Shared AI setup docs

```text
/Users/m-shogo/AI/shared/setups/macbook-m5pro
├── Brewfile
├── setup-summary.md
└── directory-structure.md
```
