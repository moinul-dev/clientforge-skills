---
name: reply-handler
description: Classify a prospect's reply — interested, not interested, price question, or other — and draft the right response for each, with a holding reply and human handoff for price, service or payment questions. Use when a user receives a reply to outreach and is unsure how to answer without losing the lead or overcommitting.
---

# Reply Handler

## Purpose

The reply is where outreach turns into work — or dies. This skill reads
what the prospect actually said, classifies it, and drafts a response
that keeps momentum without inventing prices, terms or promises.

## Inputs

Ask only for what is missing:

- The prospect's reply, pasted exactly
- The original message it answers, if available
- What the user can actually offer next (a call, a sample, a demo)
- Anything the user has already told this prospect about price or scope

## Workflow

1. **Classify the reply into one of four types:**
   - **Interested** — asks for more, agrees to a call or sample,
     describes their situation.
   - **Not interested** — a clear no, "not now", or an opt-out.
   - **Price / service / payment question** — asks what it costs,
     what is included, or how payment works.
   - **Other** — auto-reply, wrong person, question you cannot answer
     from what you know, or anything ambiguous.
2. **Draft by type:**
   - *Interested:* thank them, answer their actual question, propose
     one concrete next step with a choice of times or a single easy
     action. If they want a demo or sample, hand over to
     `demo-brief-builder` — ask requirements before building anything.
   - *Not interested:* a short, gracious close. Thank them, wish them
     well, leave the door open in one line. Then stop contacting them
     and note the do-not-contact rule. "Not now" gets the same respect;
     ask once whether a later check-in is welcome, and honour the answer.
   - *Price / service / payment:* **holding reply + human handoff.**
     Acknowledge the question warmly, explain that an accurate answer
     depends on scope, ask the one or two scope questions that matter,
     and flag clearly to the user: *this conversation now needs you
     personally.* Never invent a quote, discount, payment term or
     deadline to keep the thread moving.
   - *Other:* say what it appears to be and draft the safest useful
     response, or recommend no response (auto-replies, bounces).
3. **Mirror their tone and length.** A two-line reply gets a short
   answer, not a brochure.
4. **End every draft with one clear next step** or a clean close —
   never a dangling "let me know".

## Output format

```markdown
## Classification: [type]
**Why:** [the words in their reply that show it]

## Draft response
[Draft]

## For you (not to send)
- Next step if they say yes: ...
- Watch out for: ...
- [If price/payment: HANDOFF — answer this one personally.]
```

## Quality rules

- Answer the question they asked before adding anything of your own.
- Speed matters; keep drafts ready to send with minimal editing.
- Never argue with a no, and never re-pitch inside a thank-you.

## Guardrails

- **Draft only.** The user reads, approves and sends.
- Never quote a price, invent terms, or promise results, timelines or
  availability the user has not confirmed.
- An opt-out or clear no ends outreach to that person immediately and
  permanently, across every channel.
- Keep the prospect's personal details inside this conversation; do
  not repeat private information in the draft.
