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
