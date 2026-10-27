# All-format YouTube collection (October 27, 2026)

This extension of the **UW CIP Minnesota narrative study** supports standard uploads, short-form candidates, currently live streams, and completed/archived livestreams. One unique **YouTube video ID** is the unit of observation, even if a live broadcast becomes an archived recording. Code separate time-bounded segments for long broadcasts.

The local research workbook \`Minnesota_YouTube_All_Formats_Research_Master_2026-10-27.xlsx\` preserves **31 previously indexed YouTube leads**, all **83 original TikTok posts**, and adds a master sheet, segmented-video coding, livestream snapshots, and an all-format retrieval plan. **No live YouTube API queries were run:** no API key was available. The workbook is not committed here because it contains user/content identifiers and unreviewed claims.

Run locally from repository root:
\`\`\`bash
export YOUTUBE_API_KEY='YOUR_KEY'  # store safely; never commit
python cross_platform/collect_youtube_all_formats.py --queries cross_platform/queries_all_formats.csv --dry-run
python cross_platform/collect_youtube_all_formats.py --queries cross_platform/queries_all_formats.csv --modes all,completed --start 2025-12-20T00:00:00Z --end 2026-02-01T00:00:00Z --max-pages 1 --max-search-calls 20
\`\`\`

Use a separate dated collection for \`--modes live\` during present-day monitoring, and \`--modes completed\` for the historical archived-live stratum. For older Feeding Our Future material use an earlier bounded date window. **Do not mix distinct underlying cases merely because their search keywords overlap.**

- API \`search.list\` calls cost 100 quota units each; \`videos.list\` calls cost 1. Keep hard caps and a dated query log.
- \`videoDuration=short\` is deliberately **not** applied. A video of ≤180s is only a potential Short; check the YouTube Shorts surface manually.
- \`liveStreamingDetails.actualStartTime\` and \`actualEndTime\` identify live provenance and completion, while \`snippet.liveBroadcastContent\` reflects a time-sensitive state. These are separate from duration and upload title.
- The script stores one deduplicated row per public video ID; query overlap and engagement snapshots are separate. No video, captions, comments or live chats are downloaded.
- A long recording may contain several narrative roles; segment-level coding should record in/out time and human-coded context.
- Treat ethnicized search phrases as **observed rhetoric**, not facts about communities. Allegations require corroboration from reliable primary sources.
- Keep identifying URLs, screenshots, accounts, private chats and the raw workbook **out of GitHub**. Obtain ethics/IRB guidance before sensitive multilingual public-channel collection.
- Match a TikTok record to a YouTube upload as an *exact repost* only with documented audiovisual identity or explicit credible attribution.

Official sources:
https://developers.google.com/youtube/data/reference/rest/v3/search/list
https://developers.google.com/youtube/data/reference/rest/v3/videos/list
https://developers.google.com/youtube/data/reference/rest/v3/videos
