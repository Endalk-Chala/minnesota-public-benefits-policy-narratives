# Deeper Telegram and cross-platform narrative tracing protocol

**Status:** proposed research design, 27 October 2026. UW CIP Minnesota community fellowship project.

## Research question

How do claims about Minnesota childcare and public-benefit allegations move between TikTok, YouTube, public Telegram channels, news media, and official discourse; how are they translated, adapted, challenged or corrected; and what evidence shows institutional uptake?

**Current evidence base:** 83 TikTok exploratory observations (44 daycare, 39 Feeding Our Future), 31 web-indexed YouTube leads, and eight publicly indexed Telegram channel-page leads. There are **zero verified individual Telegram posts and zero confirmed TikTok/YouTube–Telegram repost links**. The eight leads are not a representative Telegram sample.

## Units of analysis

1. **Artifact** — dated TikTok post, YouTube video, public Telegram message (only if authorized), published news item, or official record.
2. **Specific claim** — proposition carried by one or more artifacts; distinct from accuracy, rhetoric and audience.
3. **Relationship** — hyperlink, source credit, matched audiovisual reuse, documented translation, adaptation, thematic parallel, or uncertain.
4. **Narrative episode** — bounded sequence of related claims, criticism and response.
5. **Institutional event** — separately verified statement, ruling, investigation or policy action; never automatically attributed causally to a post.
6. **Community interpretation** — permitted public expressions or separately consented interview evidence, not inferences about all immigrant-community members.

## Deep-tracing procedure

1. Select 3–5 dated anchor artifacts from the existing TikTok/YouTube records (allegation, reporting, response, correction).
2. Establish bounded search windows (days 0–1, 2–3, 4–7 and 8–30 after each anchor). Record when discovery is incomplete. Keep December 2025 daycare allegations separate from Feeding Our Future prosecutions.
3. Record original-language phrasing, distinct claims, actors' institutional roles, format, and whether evidence is original, quoted, edited or synthetic.
4. Review the eight public Telegram channel-page **leads** for subject relevance, audience language, type of channel, accessibility and permissions. Do not treat a channel index page as an individual post or infer it reaches all Somali-speaking residents.
5. Only after relevant permissions and institutional ethical review, compare any eligible public-post examples for forward/source credit, media reuse, translated restatement, reframing, added or deleted qualifiers, and call to action.
6. Construct a directed evidence-rated link graph for documented content relationships. Record thematic parallels separately; time order does not itself establish a link.
7. Overlay a chronological timeline of verified journalism, official statements and public administrative or court activity without drawing causal arrows absent direct supporting evidence.
8. Double-code a diverse pilot sample for claim, framing, relationship, translation changes and emotion; adjudicate disagreements. Translation needs competent Somali/Amharic/Afaan Oromo review where relevant.

## Evidence-rating rules

- **A — Direct**: source hyperlink/credit verified at both ends or exact audiovisual reuse confirmed by reviewers.
- **B — Strong adaptation**: distinctive edited audiovisual excerpt or independently checked translation with clear source connection.
- **C — Parallel narrative**: same proposition without demonstrable connection; **not** an edge in the diffusion graph.
- **U — Undetermined**: material unavailable or inconclusive.
- **X — Rejected**: suspected relationship disproven.

Even an A-rated hyperlink shows a *citation*, not evidence that every recipient watched or believed the source. Record the precise relationship type.

## Data tables (local secure storage only)

- Artifacts (one unique platform item; archived YouTube livestream retains video ID)
- Claims ledger (claims and evidentiary status)
- Relationships (separate many-to-many table, template included)
- Search-session audit (date, query, access, source, ranking limits, inclusion/exclusion)
- Narrative episodes and event timeline
- Coding decisions, translations and reviewer adjudication
- Optional consented interview metadata

Core relationship fields in companion blank CSV: relationship ID, source/target private identifiers, platforms, relation type, evidence grade, observed UTC dates, language/frame shift, secure evidence note, two coders, adjudication and causality claim.

## Interpretation and ethics

Telegram channel view counters are approximate, include forwarded copies, and may repeat-count views; they cannot identify who forwarded a message or establish unique reach. https://telegram.org/faq_channels

Telegram administrators of eligible channels may have channel statistics, but those are not automatically public or authorized for outside research. https://core.telegram.org/api/stats

Telegram content licensing and bot terms restrict harvesting, aggregation and automated dataset-building. Do not run unauthorized crawlers, bots, private-chat collectors or history scrapers. Obtain explicit permissions and institutional guidance where required. https://telegram.org/tos/content-licensing and https://telegram.org/tos/bot-developers

Ethnicized search expressions are observed *rhetorical terms*, not factual labels for a whole community. Avoid identifying private people or publishing sensitive raw records. Keep the original spreadsheets and identifiable post links outside GitHub. Make no claims of causal policy influence without evidence beyond chronology.

## Next research output

A verified narrative-family inventory with evidence-rated relationships and a separate event timeline. Mark genuine repost/translation edges distinctly from thematic similarity, and retain 'not known' results. Do not pretend that the existing eight Telegram channel leads contain verified messages.

**This protocol does not create new Telegram observations or authorize Telegram scraping.**
