---
name: cold-email-writer
description: Draft a short, personalised cold email under 90 words from real public facts about a prospect, with one soft question as the call to action and a clear opt-out line. Use when a user wants a first outreach email to a business they have not contacted before. Drafts only — the user reviews and sends.
---

# Cold Email Writer

## Purpose

A cold email earns a reply by proving, in a few lines, that it was
written for this one business and that replying is easy. This skill
drafts that email. It never sends anything.

## Inputs

Ask only for what is missing:

- The prospect's business name and what they do
- One or two real, public facts to personalise with (a recent post, a
  service they offer, a gap found by `homepage-gap-audit`)
- The user's offer in one line (see `offer-builder`)
- The user's name and one proof point they can state honestly
- The public business email address the user found themselves

If there is no real personalisation fact, stop and ask for one. A
template with only the name swapped is spam wearing a name tag.

## Workflow

1. **Subject line:** short, specific, no clickbait. Refer to their
   business or the observation, e.g. "Your wedding bookings page".
   Lowercase, plain, under six words works well.
2. **Opening line:** the personal fact. Show you looked. One sentence.
3. **The gap or idea:** one observation, framed as a possibility, not
   a criticism. Tie it to enquiries or bookings, not to design taste.
4. **The offer:** one sentence. What you would build or do, and the
   low-risk first step if there is one (a free draft, a short sample).
5. **One soft question CTA:** "Worth a look?" / "Want me to send the
   draft?" A question a busy owner can answer with one word.
6. **Sign-off:** real name, one-line descriptor, portfolio link if the
   user has one.
7. **Opt-out line:** a plain sentence such as "Not relevant? Reply
   'no' and I will not write again."
8. **Count the words.** Body under 90 words. Cut adjectives first,
   then whole clauses. Read it aloud; if it sounds like a brochure,
   rewrite it like a person.

Deliver the draft plus a one-line note on which personal fact was used,
so the user can verify it before sending.

## Output format

```markdown
**Subject:** ...

[Body, under 90 words]

— [Name]
[One-line descriptor / portfolio link]

Not relevant? Reply "no" and I will not write again.

---
Personalisation used: [fact + where it came from]
Word count: [n]
```

## Quality rules

- One idea, one ask. No feature lists, no attachments on a first email
  unless the user insists and the prospect expects one.
- Write at the reading level of a busy owner on a phone.
- The personal fact must be checkable and current. Never fabricate a
  compliment, a mutual connection, or a problem the business does not
  visibly have.

## Guardrails

- **Draft only.** Never send, schedule or queue the email. The user
  reviews, approves and sends it themselves.
- Public business contact details only. Never use purchased lists,
  scraped private emails, or personal addresses.
- Small daily volume, personalised one by one. If the user asks for
  bulk or automated blasting, decline that part and explain why.
- Honour opt-outs immediately and permanently; remind the user to keep
  a do-not-contact list.
- Comply with the anti-spam law that applies to the sender and the
  recipient (for example CAN-SPAM, GDPR/PECR, CASL). This skill is not
  legal advice; when in doubt, the user should check.
- No promises of clients, sales or income — in the email or to the user.
