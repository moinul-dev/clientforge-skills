# Contributing to ClientForge

Thanks for wanting to improve the pack. A few ground rules keep it
useful and trustworthy:

## What fits here

- Improvements to an existing skill's workflow, wording or guardrails
- A new skill that covers a real gap in the client-getting path
  (offer → outreach → proposal → onboarding)
- Translations of the README or skills
- Fixes to the install scripts or validator

## What does not fit

- Anything that sends, posts or schedules messages automatically
- Bulk outreach, list scraping, or ways around platform rate limits
- Hype claims, invented results, or templates that fake personalisation

## Skill format

Each skill lives in `skills/<name>/SKILL.md` with YAML frontmatter:

```markdown
---
name: your-skill-name
description: What it does. Use when a user asks for ...
---
```

The body needs these sections: Purpose, Inputs, Workflow,
Output format, Quality rules, Guardrails. Keep it tight — roughly
60–140 lines. Folder name and frontmatter `name` must match.

## Before you open a pull request

```bash
python3 scripts/validate.py
```

It must pass. Then describe in the PR what changed and, if you tested
the skill with a real agent, what prompt you used and what came back.

By contributing, you agree your contribution is licensed under the
MIT licence in [LICENSE](LICENSE).
