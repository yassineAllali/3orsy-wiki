# The marketplace — problem, solution, scope

Reference. Source: Notion Bible §2–§6, §12 (migrated 2026-12-05).

## The problem
No platform exists. Discovery runs through Instagram/Facebook (no prices, availability or filters; many DMs unanswered), word of mouth (useless for a category the family never hired) and showing up in person (impossible from Lyon). Nothing lets a couple verify a vendor before committing money.

Diaspora couples feel it worst: no visits or tastings, a network one generation out of date, time-zone friction, planning compressed into one trip, no way to replace a bad vendor found on arrival. Local couples suffer from volume and noise instead.

## The four mechanics
| Mechanic | Concretely |
|---|---|
| Structured search | Filter by city, category, price — a query with an answer, not a feed |
| Verified vendors only | Checked against a written playbook before going live ([trust](../trust/verification-policy.md)) |
| Professional vendor pages | Real photos, description, price indication, category, city, badge — built by 3orsy at launch |
| Response-time ranking | Fast responders rank higher. Responsiveness is an emergent outcome of value, not an enforced obligation. Phase 1 contact-event frequency is deferred to post-launch; phase 2 adds ratings and repeat contacts |

## Couple journey
Lkhutba (engagement) → discovery via SEO / Instagram / diaspora groups → search & filter → vendor page → WhatsApp handoff → vendor replies → booking off-platform, direct, no commission.

- 3orsy takes no cut and processes no payments; "contact direct, sans commission" is said in copy.
- A couple books a stack of vendors per event, across several events ([ceremony arc](../culture/ceremony-arc.md)). The product must support them coming back six times.

## Vendor journey
Outreach (warm network, direct, referral) → verification → concierge onboarding → agreement signed → live with badge → mini-dashboard → monthly value report.

- Concierge onboarding is deliberate: a web form is the friction that kills supply. The founder builds the page; the vendor sends photos on WhatsApp and says yes.
- Referral chain: every onboarded vendor introduces two peers.

## Categories and cities
- Core categories {product.category-count: 7}, all required per launch city:

| # | Category (FR) | Active at | Note |
|---|---|---|---|
| 1 | Salles des fêtes / venues | l3ars | Highest-value booking |
| 2 | Traiteurs | l3ars, lhenna, day after | Menu tiers, not per-head only |
| 3 | Negafa | lhenna, l3ars | Never translated; the differentiator |
| 4 | Photographes & vidéastes | all stages | |
| 5 | Orchestres / DJ / Dakka | lhenna, l3ars | Never "chikhat" |
| 6 | Caftans & tenues | lhenna, l3ars | A wardrobe, not a dress; regional names as filters |
| 7 | Beauté (coiffure, maquillage, henné) | hammam, lhenna, l3ars | Henna artist ≠ general beauty |

- Amariya is a negafa add-on and bookable line item, not an eighth category.
- Launch cities: {product.cities: Casablanca, Rabat, Marrakech} — Casablanca for volume, Rabat for proximity and quality, Marrakech for diaspora destination weddings.
- Density rule: a category with fewer than three live options in a city is hidden in that city, not shown thin. If supply falls behind, cut to two cities rather than dilute.
- Past bug: a matcher folded makeup and dress into negafa, collapsing two categories with distinct spend. Categorization logic lives in one place only.

## MVP scope (MoSCoW, frozen)
| Priority | Scope |
|---|---|
| Must | Search & filter by city/category/price · verified vendor pages · WhatsApp handoff · full FR/AR with tested RTL · mobile-first · basic analytics (searches, page views, contacts per vendor) |
| Should | Vendor mini-dashboard · real testimonials · SEO-ready pages (indexable vendor pages, city/category landing pages) |
| Could | Favourites/shortlist · side-by-side comparison · pre-launch email capture |
| Won't (post-launch) | Planning tools · payments/booking · vendor billing · star-rating reviews |

Nothing enters Must without something leaving (red line 20).

## Product principles
1. Mobile-first — often on poor connections.
2. WhatsApp-native — don't build a chat.
3. Arabic is never secondary — every screen tested in RTL on a real device.
4. Zero-result searches are the supply map — instrument them; they set weekly recruitment priorities.
5. Structure follows the ceremony arc, not the Western template.
6. Launch needs boring and automated, not bulletproof; hardening is deferred post-launch.

## Metrics
- **The one number at launch:** vendor page views and WhatsApp clicks per week. Quote requests sent per week becomes the target once the contact-engagement epic ships (post-launch).
- Trust: vendor page completeness (target 100%) · satisfaction of the first 50 couples, via WhatsApp follow-up · vendor median response, tracked manually during beta.
- Growth: WhatsApp contacts · waitlist conversion · referral vs outbound vendor sign-ups (rising referral share = healthy flywheel) · zero-result search rate falling month over month.
- Brand: Instagram growth and saves on vendor spotlights · organic traffic to SEO guides · unprompted mentions in diaspora groups.
