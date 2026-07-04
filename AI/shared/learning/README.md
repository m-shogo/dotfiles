# Learning

AI作業を少しずつ賢くするための横断メモです。

## Files

- `lessons-learned.md`: ミス、繰り返しの摩擦、良かった進め方、長期的な好みのログ。
- `decisions.md`: なぜその運用にしたかを残す判断メモ。

## Promotion path

```text
lesson
→ lessons-review
→ playbook or checklist
→ project instructions when project-specific
→ global rules only after approval
```

## Review command

Run:

```bash
lessons-review
```

This prints promotion candidates from `lessons-learned.md`:

- global rule candidates
- project rule candidates
- playbook/checklist candidates
- stale captured entries

For automation or AI handoff:

```bash
lessons-review --json
```

Useful views:

```bash
lessons-review --action-plan
lessons-review --repo boat-pon
lessons-review --monthly
```

`lessons-review` is read-only. It proposes review targets but never edits global rules, project files, playbooks, or checklists.

## 方針

- global rulesを重くしすぎない。
- まずlessons、playbooks、checklistsに蓄積する。
- 何度も出るもの、長期的に重要なものだけ昇格候補にする。
- 自動昇格はしない。自動レビュー・自動提案までに止める。
