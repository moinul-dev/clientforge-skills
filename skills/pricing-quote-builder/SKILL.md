---
name: pricing-quote-builder
description: Build a freelance quote from the agreed scope and the user's own rate inputs, showing the maths line by line and warning where scope creep usually hides. Use when a user needs to price a project, sanity-check a number before sending it, or explain a quote to a client without inventing market rates.
---

# Pricing Quote Builder

## Purpose

Pricing anxiety usually comes from one number with no visible reasoning.
This skill turns scope into line items using the user's own rates, so
the total can be explained, adjusted and defended — and so the user
sees what they are giving away before they send it.

## Inputs

Ask only for what is missing:

- The scope: deliverables, pages/features, revision rounds
- The user's own inputs: hourly or day rate, or past prices for
  similar work, and the minimum they will accept
- Estimated hours per deliverable, including meetings, revisions,
  admin and handover — not just production time
- Direct costs: licences, stock, fonts, hosting the user pays for
- Currency, tax treatment the user applies, and payment milestones

If the user has no rate yet, help them derive one from their target
monthly income and realistic billable hours. That is their number,
built from their life — not a market statistic.

## Workflow

1. **Break the scope into line items.** One row per deliverable, with
   hours and rate. Vague scope gets a question, not a guess.
2. **Add the invisible work.** Discovery, revisions, project
   management, handover and support window, each as its own line.
   Freelancers lose money in the lines they forgot to write.
3. **Show the maths.** Hours × rate per line, subtotal, direct costs,
   tax if applicable, total. Round the final figure the way the user
   prefers and say that you rounded.
4. **Sanity-check.** Compare against the user's minimum and any past
   similar project they mentioned. Flag if the total is below their
   floor, and which lines caused it.
5. **Offer options only if useful.** A smaller scope at a lower price
   (remove deliverables, never just discount the same scope) and,
   where sensible, an expanded option. Each option lists exactly what
   changes.
6. **Name the scope-creep traps** for this project: "just one more
   page", content arriving late, extra revision rounds, integrations
   nobody mentioned. Suggest the sentence the user can put in the
   proposal for each.
7. **State validity and milestones** as the user defines them, with
   placeholders where they have not decided.

## Output format

```markdown
| Item | Hours | Rate | Amount |
|---|---|---|---|
| ... | | | |
| **Total** | | | **[currency] [amount]** |

## Notes
- Assumptions: ...
- Not included: ...
- Scope-creep watch: ...
- Milestones: [as user defines / placeholder]
- Valid until: [placeholder]
```

## Quality rules

- All rates come from the user. If a number is an estimate, label it
  an estimate and show what it assumes.
- Never present invented "market rates", averages or competitor prices
  as facts. If the user wants market research, say that needs real
  sources, not this skill's imagination.
- The quote and the proposal scope must match line for line.

## Guardrails

- The user sets and approves every price. This skill calculates; it
  does not decide what the user is worth.
- No fake discounts, inflated "was" prices, or pressure deadlines.
- Flag tax, contract and payment-protection questions as things to
  confirm locally; this is not financial or legal advice.
- Do not share the user's rates or margins in any client-facing text.
