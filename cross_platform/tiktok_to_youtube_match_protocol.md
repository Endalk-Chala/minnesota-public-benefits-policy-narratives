# Matching TikTok observations with YouTube material (pilot)

This protocol complements the *local-only* `Minnesota_TikTok_to_YouTube_Replication_Workbook.xlsx`. **Do not upload that workbook** to GitHub: it contains individual post URLs, account handles, and material requiring privacy assessment.

## Evidence base and intent

The original local TikTok workbook contains **83 exploratory observations**: 44 assigned to the Minnesota daycare theme and 39 to Feeding Our Future. The rows include TikTok video/photo URLs, usernames, time stamps, themes and an account-type placeholder; captions and narrative coding remain incomplete. The original time range extends from October 2024 through September 2026, although the main daycare wave began in December 2025. Do not restrict every search to a single December–January interval.

Two distinct questions must remain separate:

1. **Narrative parallelism:** Does a similar allegation, response, event, or narrative appear on YouTube during a documented period?
2. **Cross-platform reuse:** Is an identifiable TikTok item reposted, excerpted, credited, remixed or otherwise directly connected to a specific YouTube item?

Not all TikTok items have a YouTube equivalent; adding one YouTube row for every TikTok row as if the pairs were true matches would introduce systematic misclassification.

## Suggested workflow

1. Choose an original TikTok row, verify the link, and record distinctive spoken phrases, visible on-screen words, news clips, visual scenes, and any reliable source credit in **secured local notes**. A username or shared broad topic is insufficient.
2. Search YouTube for (a) topical keywords and (b) distinctive identifiable content elements when available. Record query, collection time, date window, retrieval method, ranking/page bounds, and whether the item appears to be a Short.
3. For systematic metadata retrieval use the official YouTube Data API script in `cross_platform/collect_youtube.py`, defining **separate runs** for historical Feeding Our Future and the later daycare wave. No YouTube API access or live results are implied by the matching workbook.
4. Use `videoDuration=short` only as a broad discovery filter. It means **less than four minutes** and does not exclusively return the YouTube Shorts format. Verify Shorts status separately.
5. Store one YouTube record per unique YouTube video ID, even where the video matches multiple TikTok posts. Track many-to-one or one-to-many relationships in the **TikTok to YouTube matches** worksheet.
6. Classify each candidate: **same footage/direct repost; edited excerpt/reuse; explicitly credited/linked; same narrative only; not related; uncertain**. Write evidence in a separate field and keep **same narrative only** distinct from actual diffusion.
7. Search for original allegations, amplifications, corrections, neutral reporting and institutional responses, avoiding a one-sided discovery frame.
8. Maintain original-language materials and validate Somali, Amharic or Afaan Oromo queries and translations with competent reviewers. Do not invent non-English query translations.
9. Exclude private posts and direct messages; avoid posting identifiers publicly. Use the local/institutionally approved secure storage for the candidate log.

## Match confidence standard

- **Confirmed reuse:** same identifiable audiovisual content or clear source attribution and a verified link. Record the evidence.
- **Possible reuse:** substantial content similarity but alternative explanations are credible; requires a second review.
- **Narrative parallel only:** same topic but no content-level or attribution evidence.
- **No match:** searched within documented bounds without identifying a valid candidate (does not prove none exists).

**No confirmed TikTok–YouTube pairs were available at toolkit creation.** The matching list is a research worklist, not a dataset of verified matches.

Official API reference: https://developers.google.com/youtube/data/reference/rest/v3/search/list

## Pilot web discovery: 27 October 2026

Using the locally held 44-post Minnesota-daycare TikTok sample, a bounded external web search identified **nine URL-addressable YouTube video leads**, including the full-length December 26, 2025 creator source, December 29–30 newsroom responses, a January 7 commentary video, two January short-form candidates, and an April follow-up short-form candidate. **Three are short-form/Shorts candidates**, but actual YouTube Shorts classification and audiovisual equivalence require human review. No YouTube API key was available.

**Important result:** **0 confirmed item-level TikTok-to-YouTube audiovisual matches**. The restricted TikTok URLs did not permit direct inspection, and the original TikTok tracker lacks caption/summary text. Three videos in the TikTok sample are by the same creator as the December 26 YouTube original, but **shared creator identity does not demonstrate that the video clips are identical**. One of the three TikTok creator posts predates the December 26 original YouTube release, strengthening the need for chronological screening.

The nine public YouTube page links and search audit are in the locally exported, **not committed** research workbook: `Minnesota_Daycare_YouTube_Discovery_Pilot_2026-10-27.xlsx`. The repository stores method and code, not linkable per-person platform observations.

For contextual verification, publicly indexed YouTube videos include the December 26 original `https://www.youtube.com/watch?v=r8AulCA1aOQ`, a December 29 KARE 11 state-response report `https://www.youtube.com/watch?v=uBgjxJFynDI`, and a December 30 KARE 11 center visit `https://www.youtube.com/watch?v=4oqtRIMJXbw`. Treat creator allegations as claims, not findings of established fraud. Records located through third-party indexing are candidates pending on-platform recheck and permissioned institutional review.

### Next sampling steps

1. Conduct a first human audiovisual review of the three TikTok posts by the original source creator; compare visual scene, spoken content, and on-screen text against the indexed long-form YouTube source and explicit YouTube excerpts.
2. Re-run the historical initial-wave queries with the official YouTube API when authorized and configured, then include corrections, rebuttals, investigative journalism and later waves as separate strata.
3. Record sample inclusion, unavailable links and exposure/ranking constraints. Short duration or `#shorts` alone does not guarantee the actual platform format.
4. Keep the original 83 TikTok rows immutable; record only verified item-level relationships in the matching crosswalk, allowing one-to-many relationships.


## Indexed YouTube expansion: 27 October 2026 (second pass)

A second bounded, **web-indexed** discovery pass added **12 distinct YouTube watch-page IDs** to the nine recorded in the first pilot, for **21 unique YouTube video IDs**. The expanded local-only workbook `Minnesota_Daycare_YouTube_Expanded_Dataset_2026-10-27.xlsx` retains all 83 original TikTok records (44 daycare), the previous nine video leads, updated cross-platform intake, provisional channel/role data, a per-video metadata-review queue, and expanded discovery notes. **The workbook and individual linked post identifiers are not committed to GitHub.**

The indexed discovery pass deliberately searched for multiple roles: creator and political commentary, licensed daycare provider responses, local/national reporting, public agency statements, challenges/counterspeech, and comedic/animated depictions. Twelve indexed watch pages identify the corresponding video, channel and publication date, but the videos were **not audiovisually screened**. There are **four possible short-form/Shorts leads**, not four verified Shorts. One politically themed candidate, YT-020, has a direct video page but only *secondary* topical corroboration and must be screened for relevance before final inclusion.

**Current evidence level:**
- 21 metadata-based YouTube video leads, not a representative sample, an API census, or fully coded items.
- 0 verified audiovisual matches to TikTok posts; source re-use and newsroom cross-syndication must be manually evaluated.
- Indexed engagement counts for 12 new leads have no standardized measurement timestamp; they cannot be compared as contemporaneous rates or aggregated as a reliable platform reach estimate.
- Some results report allegations about fraud; no finding of wrongdoing is inferred merely from a claim, video title or narrator.
- Satire or animation must be classified separately from documentation of real-world events.
- Direct identifiers and URLs stay in secure working materials rather than the repository.

**Next step:** run bounded official YouTube Data API sampling once configured, screen and classify each video, validate Shorts format, and report selection/ranking and temporal window limitations. See `cross_platform/collect_youtube.py` and the sample query file.
