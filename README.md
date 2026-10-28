# Narrative Flows, Policy Response, and Community Information Integrity in Minnesota

**University of Washington Center for an Informed Public (CIP) Community Fellowship project**

This project examines how narratives concerning fraud, public benefits, child-care assistance, immigration, and publicly funded social programs in Minnesota circulate across digital platforms, gain political and institutional attention, and move into multilingual community information spaces.

A parallel community-facing stream develops an information-integrity curriculum for educators working with immigrant and multilingual communities, using real-world cases to strengthen source evaluation, verification, and navigation of high-stakes information.

## Research focus

The project is interested in several connected processes:

- how narratives emerge and gain prominence across platforms;
- how creators, news outlets, political actors, and institutions participate in their circulation;
- how narratives change as they move across YouTube, TikTok, Facebook, Telegram, X, news media, and other spaces;
- how narratives are taken up in political and policy debates;
- how governmental investigations, administrative actions, policy responses, and enforcement developments relate temporally and discursively to these narratives;
- how information reaches immigrant and multilingual communities through Telegram, ethnic/community media, and interpersonal networks;
- how community educators can help people evaluate and navigate high-stakes information.

## Methodological principle

The project distinguishes **narrative circulation, political uptake, governmental response, community interpretation, and causal influence** as separate empirical processes.

It does not assume that online narratives caused particular policy, funding, administrative, or immigration-enforcement decisions. Questions of influence or causation will be addressed only where the available evidence and research design support such claims.

The project will also distinguish verified events, allegations, political framing, media interpretation, and disputed or unresolved claims rather than treating them as equivalent.

## Initial research streams

### 1. Cross-platform narrative flows

Study how narratives concerning fraud, public programs, immigration, and immigrant communities emerge, spread, change, and gain prominence across digital platforms.

### 2. Policy and institutional response

Document political uptake, investigations, hearings, administrative actions, funding decisions, policy responses, and related institutional developments without presuming causal relationships.

### 3. Community information flows

Examine how high-stakes information enters and circulates within multilingual community spaces, including Telegram, ethnic/community media, and interpersonal networks, with appropriate attention to privacy, consent, and research ethics.

### 4. Community educator curriculum

Develop a reusable, facilitator-oriented information-integrity curriculum for community educators working with immigrant and multilingual communities.

The curriculum will focus on source evaluation, verification, translated and forwarded information, public programs, immigration, health information, public policy, and responsible sharing.

## Current stage

The project is currently in an exploratory and infrastructure-building phase. Immediate work includes identifying relevant creators, channels, narratives, community information spaces, policy events, data-access possibilities, and an initial pilot sampling frame.

## Cross-platform collection pilot (October 2026)

Research protocol, official YouTube Data API metadata collector, manual public-link intake, documented search queries and Git privacy rules are in [cross_platform/](cross_platform/README.md). The manually collected TikTok workbook and identifying observations are kept **out of GitHub** pending privacy and ethics review.

## All-format YouTube expansion (October 2026)

The research study now includes normal YouTube uploads, short-duration candidates, current live streams, archived livestreams, and segment-level coding for long broadcasts. See [all-format research design](cross_platform/all_format_design_2026-10-27.md), [metadata collector](cross_platform/collect_youtube_all_formats.py), and [bounded search queries](cross_platform/queries_all_formats.csv). The original 31 YouTube leads and 83 TikTok records remain in secure local research files, **not** this repository. Metadata collection requires a locally configured YouTube API key and has not been run here.

## Telegram discovery and permitted research intake (October 2026)

The cross-platform pilot now has a separate Telegram discovery and consent/permission-gated intake framework. See [Telegram research protocol](cross_platform/telegram_research_protocol_2026-10-27.md) and [offline intake validator](cross_platform/telegram_public_intake.py). Eight search-indexed public channel-page leads were identified, **not** eight verified posts; no private messages, channel histories or raw data were harvested. Identifying research materials remain in a local working workbook, outside GitHub. Telegram's platform terms limit automated content aggregation.

## Five-anchor narrative pathway pilot (October 2026)

An evidence-graded pilot reconstructed five selected video/clip anchors, 14 documentary evidence nodes and 12 proposed relationships; see the [pilot report](cross_platform/five_anchor_deep_trace_pilot_2026-10-27.md). Two **publicly indexed** Telegram message leads explicitly credited the original video creator; no direct Telegram–TikTok–YouTube audiovisual repost has yet been verified. The item-level Excel workbook stays off GitHub in secure working storage.
