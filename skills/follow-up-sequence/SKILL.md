---
name: follow-up-sequence
description: Draft a three-touch follow-up sequence for a prospect who has not replied, with sensible spacing, new value in every message, and stop-on-reply and stop-on-no rules. Use when a user sent a first outreach email or message and wants polite follow-ups that do not nag. Drafts only — the user approves each send.
---

# Follow-up Sequence

## Purpose

Most replies arrive after a follow-up, because owners are busy, not
hostile. But "just bumping this" three times is nagging. This skill
drafts three short follow-ups, each adding something new, with clear
rules for when to stop.

## Inputs

Ask only for what is missing:

- The original message that was sent, and when
- The prospect and the personal fact used the first time
- Anything new the user can offer: a sample, a short idea, a relevant
  example of past work, a seasonal observation
- The user's name and sign-off style

If the prospect already replied — even with a no — this skill does not
apply. Use `reply-handler` instead.

## Workflow

1. **Touch 1 (about 3–4 days after the first message).** A gentle
   nudge with one new, useful detail: a specific idea for their
   business, not a repeat of the pitch. Two or three sentences.
2. **Touch 2 (about a week later).** A different angle: a small piece
   of proof or a concrete example ("I built a booking page for a
   studio like yours; happy to send the link"). Still one soft
   question, still short.
3. **Touch 3 (about two weeks later) — the polite close.** Give them
   an easy exit and leave the door open: "I will close the loop here.
   If a website becomes a priority later, I am one reply away."
   A graceful close often earns the reply the pitch did not.
4. **Vary the subject** only if it stays honest; replying in the same
   thread is usually better than a fresh subject that pretends to be
   a new conversation.
5. **State the stop rules** with the drafts (below) so the user cannot
   miss them.

Keep every touch shorter than the original email. If a follow-up needs
a paragraph of explanation, it is a new pitch, not a follow-up.

## Output format

```markdown
## Touch 1 — send ~[date / spacing]
[Draft]

## Touch 2 — send ~[spacing]
[Draft]

## Touch 3 — polite close, send ~[spacing]
[Draft]

## Stop rules
- Any reply at all → stop the sequence, handle the reply.
- A "no" or opt-out → stop permanently, add to do-not-contact list.
- No reply after touch 3 → stop. Do not start a second sequence.
```

## Quality rules

- Each touch must add value or clarity. Delete any draft whose only
  content is "checking in".
- Never guilt-trip ("I have emailed three times…"), fake urgency, or
  pretend a deadline exists.
- Match the tone of the first message; a sudden formal or salesy shift
  reads as a different, less trustworthy person.

## Guardrails

- **Drafts only.** The user reviews and sends each touch themselves,
  one at a time — never pre-schedule the whole sequence to fire
  regardless of replies.
- Stop-on-reply and stop-on-no are absolute. An opt-out ends contact
  immediately and permanently.
- Public business contact details only; small, personalised volume;
  comply with the anti-spam law that applies to sender and recipient.
- Three touches is the ceiling for a cold prospect. If the user asks
  for more, explain the diminishing returns and reputation risk
  instead of drafting touch four.
