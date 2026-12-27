---
name: niche-picker
description: Score possible freelance niches or prospect types by fit, ability to pay, reachability and competition, then return a ranked shortlist with reasons. Use when a user does not know who to sell to, is choosing between audiences, or wants to focus outreach on the prospect type most likely to reply and pay.
---

# Niche Picker

## Purpose

Outreach fails quietly when it aims at everyone. This skill compares the
user's candidate niches on the same four criteria, so the choice is a
reasoned shortlist instead of a guess — and so later skills (audit,
outreach, proposal) have one clear audience to speak to.

## Inputs

Ask only for what is missing:

- The service being sold (an offer from `offer-builder` is ideal)
- Candidate niches the user is considering, if any
- Skills, past clients or personal connections that give an edge
- Preferred region, language and working hours
- Minimum project value that makes the work worthwhile

If the user has no candidates, propose five to seven plausible ones from
their service and background, and label them as suggestions to score.

## Workflow

1. **List the candidates.** One row per niche, defined tightly:
   "independent dental clinics in one city" beats "healthcare".
2. **Score each niche 1–5 on four criteria:**
   - **Fit** — does the user's skill and proof match what this buyer
     already values?
   - **Ability to pay** — is one new customer worth enough to this
     business that the user's fee looks small beside it?
   - **Reachability** — can the user find public business contact
     details and a decision-maker without scraping private data?
   - **Competition** — how many freelancers already pitch this niche,
     and how generic is their pitch? (5 = crowded is bad; score
     *low* competition as 5.)
3. **Show the maths.** Total each row out of 20. Where a score is a
   guess, mark it with `?` and say what would confirm it.
4. **Rank and explain.** For the top three, give the reason it ranked
   there and the main risk (seasonality, gatekeepers, low budgets).
5. **Recommend a test.** Suggest one niche for a small, time-boxed
   outreach test (for example two weeks, a handful of personalised
   messages a day) and what reply signal would justify continuing.
6. **Name the runner-up** so the user can pivot without starting over.

## Output format

```markdown
| Niche | Fit | Pay | Reach | Low competition | Total |
|---|---|---|---|---|---|
| ... | 4 | 5 | 3 | 4 | 16 |

## Ranked shortlist
1. **[Niche]** — why it fits, main risk, first move.
2. ...
3. ...

## Suggested test
- Niche, duration, daily volume, success signal, stop signal.
```

## Quality rules

- Scores must come with a one-line justification each; a bare number
  teaches the user nothing.
- Prefer a niche where one customer is valuable to the buyer over a
  niche that is merely large.
- Do not present invented market sizes, salaries or conversion rates
  as facts. Reason from the buyer's economics in plain words.

## Guardrails

- Reachability means public business contact routes only. Never suggest
  buying email lists or scraping private personal addresses.
- Do not promise that any niche will produce clients or income; this
  is a prioritisation aid, not a forecast.
- If every candidate scores poorly, say so and suggest what to change
  (offer, price point, or audience) rather than forcing a winner.
