# Verification playbook

How-to: the procedure a human verifier runs. Human-only — agents may prepare materials, never verify. Policy → [verification policy](verification-policy.md). Source: Notion Verification Playbook T-TRU-01 v1.1 (2026-08-21; v1.0 approved 2026-08-15), migrated 2026-12-05. Operational defaults (turnaround, reference standard, ban thresholds) are revisable as volume teaches more.

## Why it works this way
Good vendors are scattered across Instagram, TikTok and Facebook with years of public work in front of an audience that reacts. Verification applies the judgement a Moroccan couple already makes when scrolling a vendor's page — deliberately, by one person, before it becomes a badge. **Qualitative by design**: numbers can be bought; consistent human judgement is harder to fool.

This does **not** relax red line 21. A convincing presence makes a strong candidate, never a listing. Restate it before every "yes".

## 1. Criteria — the qualitative rubric
Spend real time; five minutes scrolling is not verification.

**A. Social existence and activity** — the account clearly belongs to this vendor in this category · currently alive, not a page that peaked two years ago · enough history to judge.

**B. How people interact with it** — read the comments: specific and personal, or generic/bot-like/bought? · Does the vendor reply to their own comments and DMs? *(The single strongest predictor: a vendor who ignores their audience will ignore a couple.)* · A stray one-star is normal; a pattern of public complaints is a stop sign.

**C. How other vendors talk about them** — tagged by other vendors from the same weddings? · Do the taggers look established and real? · Does this vendor credit others? Strong network validation can offset a thin page.

**D. Media and page quality** — properly lit, composed, coherent style? · A professional operation or a hobbyist? · Authenticity spot-check: anything reposted or lightly edited from someone else's work? (Why the interview still exists.)

**E. The overall call** — *would I personally trust this vendor with a real wedding, based on everything public?* Genuine yes → interview. "Maybe" propped up by one dimension → no. Credible on more than one dimension is required.

**Baseline:** operates in a launch city (where they say they primarily work, confirmed in the interview) · fits one of the core categories, or close enough to a clear future one to flag.

## 2. Evidence required (before the interview)
- Social media link(s)
- Peer-tagging examples noticed (screenshot or note)
- Contact details — phone, WhatsApp, the number they actually answer
- A price indication (a range is fine)
- Two references — couples from the last 12 months

Business registration / patente is **not required at launch**, in any category: most negafas and henna artists won't have one. Revisit for high-stakes categories (large venues) once volume is proven.

## 3. Interview script
Register: professional, singular, respectful; no wedding warmth, no *mabrouk*. The interview confirms what the social review suggested and sets expectations.

**Opening**
> « Bonjour [nom], merci de prendre le temps. Je suis Yassine, fondateur de 3orsy. On construit une sélection de prestataires vérifiés pour les mariages marocains — pas un annuaire, une sélection. J'ai vu votre travail sur [Instagram/TikTok], ça prend 15 minutes, je vous explique comment ça marche et je confirme quelques informations. »

**Confirming, not discovering**
- Depuis combien de temps exercez-vous dans [catégorie] ?
- Combien de mariages faites-vous par mois / par saison en moyenne ?
- *[Authenticity]* Ce mariage-là sur votre compte — c'est vous qui l'avez réalisé ? (asked of everyone, so it never singles anyone out)
- *[Network]* Avec qui travaillez-vous souvent — un traiteur, une negafa, un photographe en particulier ? (cross-checks §1.C; surfaces new prospects)

**References**
- Pouvez-vous me donner les coordonnées de deux mariés que vous avez servis dans les 12 derniers mois ?

**Setting expectations — flat and factual** — ⚠️ *agent redraft 2026-12-06, pending Yassine's approval before use* ([decision 0054](../../decisions/0054-response-time-measurement-stays-deferred.md)): the previous line said « on mesure le temps de réponse », which is not true at launch.
> « Sur 3orsy, la réactivité compte : les prestataires qui répondent vite et de manière fiable aux couples sont mieux placés dans les résultats de recherche. Ce n'est pas une obligation contractuelle. En interne, on vise une réponse sous environ 24 heures ouvrées. Est-ce que c'est réaliste pour vous ? »

Never say « c'est dans le contrat » — Contrat Art. 5 states the opposite, and Arabic controls.

**Closing**
> « Merci. Je vais appeler vos références et je reviens vers vous sous 3 jours ouvrés. Si c'est oui, on construit votre page à partir de vos photos existantes — vous n'avez qu'à approuver. »

## 4. Reference checks
> « Bonjour, je suis Yassine de 3orsy. [Vendor] nous a donné votre contact comme référence pour votre mariage. Deux minutes, c'est confidentiel. »

- Est-ce que [vendor] a répondu rapidement quand vous les avez contactés ?
- Le résultat correspondait-il à ce qui avait été promis ?
- Y a-t-il eu un problème le jour J ?
- Les recommanderiez-vous à d'autres mariés ?

**Standard:** two references attempted; at least one reached and clearly positive to pass. If the first raises any concern, the second becomes mandatory. A specific, credible delivery complaint (no-show, materially different from what was shown, unresolved dispute) disqualifies; a minor logistical gripe is logged, not blocking.

## 5. Rejection policy
Respectful, never a closed door — referral chains matter more than any single rejection.
> « Merci pour votre temps. Pour l'instant on ne peut pas vous inclure dans la sélection — [raison courte et factuelle]. Vous êtes bienvenu(e) à nous recontacter si votre situation évolue. »

Reason codes (fixed set):
- `weak_social_presence` — fails the rubric
- `content_authenticity_concern` — reposted or unverifiable portfolio
- `failed_reference_check`
- `unresponsive_pre_verification`
- `outside_launch_cities`
- `other` — note required; frequent use means the list is missing something

Reapplication after 3 months for `weak_social_presence`, `unresponsive_pre_verification`, `outside_launch_cities` (readiness problems). Not open for `failed_reference_check` or `content_authenticity_concern` (trust problems). **Never rejected on price positioning** — filters sort price, verification doesn't.

## 6. Ban policy
**Grounds:** persistent failure to respond — grounded in Contrat **Art. 8** and **Art. 9**, never Art. 5 · a couple-reported incident confirmed on a follow-up call · portfolio fraud · misuse of the badge or listing status (implying exclusivity or a ranking that doesn't exist).

**Process**
- Non-response: reduced search ranking comes first (automatic once the contact-engagement epic ships; nothing measures it at launch — [decision 0054](../../decisions/0054-response-time-measurement-stays-deferred.md)); the badge is never touched. Still unresponsive across three contacts in a rolling 60-day window → Yassine opens a remediation conversation. An internal threshold, never told to the vendor, not a contractual mechanism.
- Fraud or misrepresentation: one strike, no warning step.
- Appeal: one reconsideration call within 14 days of a ban or rejection, heard by Yassine.

## Later, not now
An agent that scrapes social media to surface candidates is a natural evolution of T-SUP-01 (its sourcing signals are cousins of §1). Worth a backlog line once this playbook has run a few times. The interview, reference calls and yes/no stay human-only.
