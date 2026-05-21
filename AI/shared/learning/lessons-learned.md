# Lessons Learned

Append concise cross-project learnings here.

## Maintenance

- Review this file once a month.
- Merge duplicates.
- Promote reusable workflows to `../playbooks/`.
- Promote repeatable checks to `../checklists/`.
- Archive stale entries.
- Do not promote to global rules without explicit approval.


## Entry format

```md
## YYYY-MM-DD - Short title

Type: Mistake | Good pattern | Preference | Friction
Context:
Lesson:
Suggested destination: lessons | playbook | checklist | project instructions | global rules candidate
Status: captured | promoted | rejected
```

## 2026-05-19 - Ask before changing global instructions

Type: Mistake
Context: Global AI instruction files and related setup were created before explicit approval.
Lesson: For global instruction files, security settings, Git/SSH settings, shell startup files, automations, and background services, propose the change first and apply only after approval.
Suggested destination: global rules candidate
Status: captured

## 2026-05-19 - Put company-specific notes where the work happens

Type: Good pattern
Context: Codia clone and SSH alias notes were considered for shared AI references, but they are more visible inside `~/Developer/work/codia`.
Lesson: Company-specific operational notes should live in the relevant work area, while global notes should stay generic.
Suggested destination: work-area README
Status: promoted
