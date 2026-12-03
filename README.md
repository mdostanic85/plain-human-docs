# plain-human-docs

A Claude skill that writes, rewrites and updates documents (PRDs, specs, Confluence pages, Word, Google Docs, Notion, Jira, reports, release notes, meeting notes) in plain CEFR B2 English.

- Never invents facts.
- Never loses content or context from the sources.
- Works on a copy and never publishes.

Three modes: write a new document, rewrite an existing one, update an existing one with new input.

## Install

Copy `SKILL.md` into a folder named `plain-human-docs` in your Claude skills directory:

```bash
mkdir -p ~/.claude/skills/plain-human-docs
cp SKILL.md ~/.claude/skills/plain-human-docs/
```

Start a new session, then run `/plain-human-docs` with your task.

## Files

- `SKILL.md`: the skill
- `scripts/humanize_score.py`: measures the humanized score for the report (before and after), from sentence length, AI-tell words, reading ease, and dashes and semicolons
- `extras/check_facts.py`: optional script that compares two versions and lists missing IDs, links, numbers and must/should/may words
- `extras/SKILL.v1-original.md`, `SKILL.v2.md`, `SKILL.v3.md`: earlier versions

## Credits

Adapts ideas from [humanizer](https://github.com/blader/humanizer) by blader and [stop-slop](https://github.com/hardikpandya/stop-slop) by Hardik Pandya. Both are MIT licensed.
