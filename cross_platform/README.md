# Cross-platform Minnesota narrative-tracing pilot

This directory extends the UW Center for an Informed Public community-fellowship project's TikTok research to **YouTube short-video candidates, Facebook public Pages, and permissible Telegram public-channel observations**.

**Starting evidence:** the exploratory TikTok sheet contains 83 items: 44 Minnesota daycare and 39 Feeding Our Future posts. It was generated through one TikTok search originally typed "Minnisota Daycare Actvsit." Posting times are recorded but the collection date, narrative code, stance, and caption/summary fields need further review. This is a *search-exposure sample*, not a representative census.

**DO NOT COMMIT:** original workbook, handles of private individuals, source URLs linked to private individuals, screenshots, chat histories, API keys, session files, message content or raw platform exports. Code and methods are here; observations remain in secured local/institutional storage. This repository is private but not equivalent to encrypted research storage.

## Research plan

1. Use an initial December 1, 2025–January 31, 2026 pilot for the daycare event, retaining earlier Feeding Our Future records as a **separate historical stratum**. Expansion to subsequent waves or earlier related events must be logged and justified.
2. Record every search's timestamp, platform, query/channel, original language, selection rule, sort/filter, inspected pages, item counts, and gaps. A search returning no relevant items is also a result.
3. Stratify by theme (daycare; Feeding Our Future; both; other), actor type (creator, commentator, newsroom, institution, community), and role (original allegation, amplification, challenge/correction, neutral reporting, official response). These are *coding roles*, not assertions of factual accuracy.
4. Keep claims and stance separate. Claim status: substantiated, partially substantiated, unsubstantiated, contradicted, unresolved, opinion/framing, or not assessed. Link official primary-source records for verification.
5. Trace cross-platform relationships only when an explicit link, source credit, visual/audio reuse, or other documented evidence supports them. Temporal order alone does not establish diffusion.
6. Keep separate a dated official-event timeline for court findings, investigations, administrative action, legislative debate and immigration-enforcement developments. Do not imply causal effects of posts without strong evidence.
7. Validate non-English queries and translations with language-competent reviewers. Sample more than the original misspelled phrase; record Somali/Amharic/Afaan Oromo strings only after validation, not as made-up translations.
8. Double-code a stratified pilot subset (suggested 15–20%) for theme, claim, stance, and translation; adjudicate discrepancies and report reliability. Document inaccessible and deleted material.
9. Engagement is a time-specific observation. Store observation time; do not conflate YouTube's changing view-count definition with equivalent engagement on other platforms.
10. Do not report collected counts as prevalence of narratives across a platform.

## YouTube, via official API

Enable YouTube Data API v3 in Google Cloud, set \`YOUTUBE_API_KEY\` in your local environment, and run from the project repository root:

\`\`\`bash
python cross_platform/collect_youtube.py --queries cross_platform/queries.csv --start 2025-12-01T00:00:00Z --end 2026-02-01T00:00:00Z --max-pages 2
\`\`\`

The collector uses \`search.list\` then \`videos.list\` and saves local-only \`secure_data/youtube_candidates.csv\` plus \`secure_data/youtube_search_log.csv\`. Search's \`videoDuration=short\` means **under 4 minutes**, not "YouTube Shorts"; further screening for duration **at most 180 seconds** is a candidate proxy only. Manually verify the actual Shorts format and code content. API results and ordering are selective; do not claim comprehensive retrieval.

## Facebook and Telegram

**Facebook:** No unauthorized automated bulk scraping. For systematic Meta research, use the Meta Content Library/API if institutionally eligible and approved. In the meantime, hand-code only allowed *public Page* records with a search log. Do not gather private group/user profiles. Content Library data may remain in a secure research environment and be restricted from export.

**Telegram:** Current API/content-licensing terms impose particularly serious constraints on aggregated user-generated content and ML uses. Do **not** bulk-harvest public channels or use private chats/groups. Manually log minimal public-channel discovery metadata only where permission and institutional ethics review establish it is acceptable; otherwise treat the channel as a lead rather than a dataset. Never collect member lists or interpersonal message forwards.

For a manually curated CSV with columns \`platform,source_url,theme,discovery_method,privacy_tier\`, run:
\`\`\`bash
python cross_platform/ingest_manual.py --input secure_data/manual_review.csv
\`\`\`
The tool validates host domains and deduplicates locally; it does not scrape.

## Method and platform references

- https://developers.google.com/youtube/data/reference/rest/v3/search/list
- https://developers.google.com/youtube/data/reference/rest/v3/videos/list
- https://www.icpsr.umich.edu/sites/somar/meta-content-library
- https://core.telegram.org/api/terms
- https://telegram.org/tos/content-licensing

**Safeguards:** obtain CIP/UW ethics or IRB advice before broader collection. Apply heightened minimization to immigrant-community information, private persons, language-specific discussion, and stigmatizing claims. Never claim allegations are established facts simply because they were reposted.
