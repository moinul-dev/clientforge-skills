# End-to-end example (fictional)

> **Everything on this page is fictional.** The freelancer, the
> photographer, the business and every message were invented to show
> how the skills chain together. No real person was contacted, and no
> results are claimed.

**The freelancer:** "Rafi" builds simple booking websites for
photographers.
**The prospect:** "Lena Hart Photography", a wedding photographer whose
entire online presence is an Instagram profile and a link-in-bio page.

---

## 1. Offer (`offer-builder`)

Rafi's starting point: *"I make websites for photographers."*

After the skill's questions, his offer becomes:

> **One line:** I help wedding photographers turn Instagram followers
> into booked enquiries with a one-page site that shows packages,
> availability and a booking form — live in 7 days.
>
> **Risk-reversal:** First homepage draft free; you only pay if you
> want it finished.
>
> **Next step:** Reply and I will send the draft.

## 2. Presence gap audit (`homepage-gap-audit`)

What the skill recorded from Lena's public pages:

| Area | What was visible | Gap |
|---|---|---|
| Presence | Instagram + link-in-bio only, no website | Couples searching her name find only social posts |
| First 5 seconds | Beautiful photos, city mentioned in bio | No packages, no prices, no availability |
| Booking path | "DM to book" | A couple planning at midnight must wait for a reply |
| Trust signals | Strong portfolio, tagged venues | No reviews collected in one place |
| Mobile | Photos load well | Link-in-bio buttons are small and generic |
| Contact path | DM only, no public business email on the page | No route for planners who prefer email |

Top talking point: *"Your work is easy to admire and hard to book —
there is no page a couple can land on that shows packages and lets
them enquire in one tap."*

## 3. Cold email (`cold-email-writer`)

Draft produced for Rafi to review and send himself (78 words):

> **Subject:** your autumn wedding dates
>
> Hi Lena — your lakeside ceremony series last week was gorgeous,
> especially the dusk shots.
>
> I noticed couples can only enquire by DM, and there is no page
> showing your packages or which dates are still open. I build
> one-page booking sites for wedding photographers, and I would be
> glad to draft your homepage free so you can judge it.
>
> Worth a look?
>
> — Rafi
>
> Not relevant? Reply "no" and I will not write again.

Personalisation used: a real (in this fictional story) recent post,
plus the booking-path gap from the audit.

## 4. The reply (`reply-handler`)

Lena replies: *"Thanks! What would it cost, and can you show me
something first?"*

Classification: **interested, with a price question.** The skill drafts
a holding reply and flags the handoff instead of inventing a price:

> Thanks Lena! The honest answer depends on what you want on the page
> — packages, a calendar, a gallery — so I would rather quote you
> properly than guess. Happy to draft the homepage free first. Could
> you tell me which sections matter most to you?
>
> — Rafi

*For Rafi (not to send): price conversation is yours. Next step is the
demo brief below.*

## 5. Demo brief (`demo-brief-builder`)

Requirements message Rafi sends (one message, easy to answer):

> To make the draft feel like yours, could you tell me:
> 1. Any websites whose style you like? Colours to use or avoid?
> 2. Sections you want — packages, gallery, reviews, availability?
> 3. Can I use photos from your Instagram for the draft?
> 4. Links to connect — Instagram, map listing?
> 5. Where should enquiries go — email or WhatsApp?
> 6. If the draft nails one thing, what should it be?

Lena answers: warm minimal style, packages + gallery + enquiry form,
Instagram photos fine, enquiries to her business email, priority is
showing which 2027 dates are still open.

Build spec the skill produces from those answers:

- **Sections in order:** hero (name, city, one strong photo) →
  packages → open dates → gallery → reviews placeholder (marked as
  placeholder) → enquiry form to her business email.
- **Assets:** Instagram photos approved for the draft; logo is text-only.
- **Out of scope for the demo:** online payments, full calendar sync.
- **Time box:** one evening.

## 6. Proposal (`proposal-writer`)

After Lena likes the draft, the proposal opens with her problem, not
Rafi's biography:

> **What you told me:** Couples find you on Instagram, admire the
> work, then have to DM and wait — and you answer the same package
> and availability questions every week.
>
> **Deliverables:** one-page website with packages, open-dates
> section, gallery and enquiry form; mobile-first; handover call.
>
> **Not included:** copywriting beyond your supplied text, logo
> design, ongoing updates after handover.
>
> **Investment:** `[PRICE — Rafi fills this in]`
>
> **Next step:** Reply "yes" and I will send the agreement and first
> invoice.

From here Rafi would use `pricing-quote-builder` for the number,
`client-onboarding` after the yes, and `case-study-writer` after
launch — using only results Lena actually shares with him.

---

*Fictional example. Any resemblance to a real photographer is
coincidence, and no outcome is promised or implied.*
