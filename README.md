<p align="center">
  <img src="assets/banner.png" alt="ClientForge — 12 agent skills for freelance client-getting" width="100%">
</p>

<h1 align="center">ClientForge</h1>

<p align="center">
  <strong>12 agent skills that turn Claude Code / Codex into a freelance
  client-getting team</strong><br>
  offer · outreach · proposal · pricing · onboarding — with approval
  before anything is sent.
</p>

<p align="center">
  <a href="LICENSE"><img src="https://img.shields.io/badge/license-MIT-limegreen" alt="MIT license"></a>
  <img src="https://img.shields.io/badge/skills-12-black" alt="12 skills">
  <img src="https://img.shields.io/badge/sends%20anything-never%20without%20you-black" alt="Nothing is sent without your approval">
</p>

---

## What is this?

Freelancers rarely lose work because they cannot do the work. They lose
it in the gaps: an unclear offer, outreach that sounds like spam, a
reply answered too slowly, a proposal with fuzzy scope, a price pulled
from thin air.

ClientForge is a pack of 12 small, focused **agent skills** — plain
Markdown instruction files your AI coding agent (Claude Code, Codex, or
any agent that reads `SKILL.md` files) picks up automatically. Each one
does a single client-getting job well, asks only for the inputs it is
missing, and hands you a draft **you** review and send.

No accounts. No API keys. No automation that messages people behind
your back. Just better drafts, faster, in your voice.

## The 12 skills

| # | Skill | What it does |
|---|---|---|
| 1 | [`offer-builder`](skills/offer-builder/SKILL.md) | Turn a vague service into one clear offer: who, outcome, proof, risk-reversal, one CTA |
| 2 | [`niche-picker`](skills/niche-picker/SKILL.md) | Score niches by fit, ability to pay, reachability and competition; ranked shortlist |
| 3 | [`homepage-gap-audit`](skills/homepage-gap-audit/SKILL.md) | Light conversion-gap audit of a prospect's public presence (not an SEO audit) |
| 4 | [`cold-email-writer`](skills/cold-email-writer/SKILL.md) | Personalised cold email under 90 words, one soft question, clear opt-out |
| 5 | [`follow-up-sequence`](skills/follow-up-sequence/SKILL.md) | Three follow-up drafts with spacing, new value each time, and stop rules |
| 6 | [`linkedin-outreach`](skills/linkedin-outreach/SKILL.md) | Post ideas, connection notes and DMs in your voice — approval before posting |
| 7 | [`reply-handler`](skills/reply-handler/SKILL.md) | Classify a reply and draft the right response; price questions go to you |
| 8 | [`demo-brief-builder`](skills/demo-brief-builder/SKILL.md) | Ask demo requirements first, then turn answers into a build spec |
| 9 | [`proposal-writer`](skills/proposal-writer/SKILL.md) | Proposal from discovery answers: scope, deliverables, timeline, exclusions |
| 10 | [`pricing-quote-builder`](skills/pricing-quote-builder/SKILL.md) | Quote from your own rates with the maths shown and scope-creep warnings |
| 11 | [`case-study-writer`](skills/case-study-writer/SKILL.md) | Portfolio case study + social post from real results only |
| 12 | [`client-onboarding`](skills/client-onboarding/SKILL.md) | Kickoff checklist, welcome message, asset list, milestone plan |

Used together they cover the whole path: **offer → niche → audit →
outreach → follow-up → reply → demo → proposal → quote → case study →
onboarding.**

## Install

### Claude Code

```bash
git clone https://github.com/moinul-dev/clientforge-skills.git
cd clientforge-skills
./install.sh claude
```

This copies the 12 skill folders into `~/.claude/skills/`. Existing
folders with the same name are skipped and reported, never overwritten
silently. Restart Claude Code (or start a new session) and the skills
are available.

### Codex

```bash
./install.sh codex
```

Copies into `~/.codex/skills/` instead.

### Windows (PowerShell)

```powershell
.\install.ps1 -Target claude   # or: -Target codex
```

### Any other agent

Copy the folders under [`skills/`](skills/) into wherever your agent
loads skills from, or paste a single `SKILL.md` into your agent's
instructions. Each skill is self-contained Markdown with YAML
frontmatter (`name` + `description`).

### Manual install

```bash
cp -r skills/* ~/.claude/skills/
```

## Quick start

Just ask your agent in plain words — it picks the matching skill:

```text
"I build websites for photographers but my offer sounds vague.
 Help me sharpen it."
→ offer-builder

"Audit this studio's Instagram and link-in-bio page before I write
 to them: <link>"
→ homepage-gap-audit

"Draft a cold email to this bakery. I noticed their orders only
 happen over Instagram DMs."
→ cold-email-writer

"They replied asking the price. What do I say?"
→ reply-handler (holding reply + handoff to you)

"They want a demo. What should I ask before building it?"
→ demo-brief-builder
```

A full worked example — photographer with only an Instagram page, from
offer to proposal — is in [`examples/end-to-end.md`](examples/end-to-end.md).

## Guardrails (built into every skill)

ClientForge is designed to help you win work **without becoming spam**:

- **Drafts only.** Nothing is sent, posted or scheduled without your
  explicit approval. Ever.
- **Public business contact details only.** No purchased lists, no
  scraped private emails, no personal addresses.
- **Personalise from real facts.** If there is no genuine observation
  about the prospect, the skill stops and asks instead of faking one.
- **Small daily volume.** A handful of careful messages beats a blast,
  for replies and for your reputation.
- **Opt-outs are honoured immediately** and permanently, with
  stop-on-reply and stop-on-no rules in every sequence.
- **No invented numbers.** No made-up traffic, revenue, testimonials
  or market rates — and no promises of clients or income, anywhere.
- **Respect the law.** Comply with the anti-spam rules that apply to
  you and your recipient (for example CAN-SPAM, GDPR/PECR, CASL).
  This pack is not legal advice.

## Free core + ClientForge Pro

The 12 skills in this repo are the complete core workflow and they are
**free under the MIT licence** — use them, fork them, adapt them to
your trade.

Want the extras that take real ongoing work to maintain?
**[ClientForge Pro](https://www.agensi.io/skills/clientforge-pro-12-freelance-client-getting-skills)**
is live on Agensi for **$19 one-time** — fill-in templates (proposal,
quote, onboarding docs), a simple outreach tracker, niche-specific
example packs, a master skill that runs the whole flow, and updates as
agents change.

The core skills here will stay free either way; Pro is never "the same
files behind a paywall".

## Validate the pack

```bash
python3 scripts/validate.py
```

Checks every skill's frontmatter, required sections, and scans for
secret-looking strings and banned hype claims.

## Author

Built by **Moinul Islam** — [Moinul Studio](https://moinul-studio.pages.dev),
websites and AI tools for small businesses and creators.

If ClientForge helps you land a client, a ⭐ on the repo helps other
freelancers find it.

## Licence

[MIT](LICENSE) © Moinul Islam. Use it commercially, modify it, ship
it — just keep the licence notice.
