# Hashtag and keyword expansion — 27 October 2026

This is a **methods-only, private-repository** record of the hashtag- and phrase-based extension of the Minnesota daycare narrative pilot. The companion local Excel research artifact is named `Minnesota_Daycare_YouTube_Hashtag_Keyword_Expanded_2026-10-27.xlsx`, and it is **not uploaded to GitHub** due to privacy and research ethics considerations.

## Findings of the web-indexed pilot

- Previous pilot: 21 individual YouTube video IDs.
- Additional hashtag/phrase-search leads: 10 distinct video IDs.
- Aggregate lead set: **31 distinct YouTube video IDs**, with 83 original TikTok observations preserved in the local working workbook.
- Eight possible/partly identified short-form videos within the 31, including one additional AI-generated courtroom Short documented by independent fact-checkers; Shorts format remains unconfirmed for some hashtag-labeled videos.
- **Zero confirmed TikTok-to-YouTube audiovisual repost relationships**. A shared creator or common claim does not prove video reuse.
- Collection used web-indexed publisher listings, not the YouTube Data API. Search ranks, query exhaustiveness, platform formats, and engagement timestamps are not standardized. One political-reaction Shorts lead comes only from a secondary blog citing a direct Shorts URL and remains a **low-confidence screening lead**.
- Separate the original December 2025 **childcare-subsidy accusations**, follow-up official investigations and public responses, and the distinct **Feeding Our Future** court cases. One September 2026 sentencing commentary belongs to the last category; it is *not* evidence about the businesses in the December 2025 video.

## Retrieval logic and classification

Use the API-ready `cross_platform/queries_hashtag_expansion.csv` for bounded keyword discovery. Compare alternative phrasings such as `Somali fraud`, `Somalian fraud`, `Minnesota fraud`, `daycare fraud`, `#DaycareFraud`, `#MinnesotaFraud`, `#FeedingOurFuture`, and correction/response terms. **These expressions are search stimuli and video-publisher language, not descriptions of an ethnic group's behavior or established facts**.

Record actual query text, execution timestamp, platform/API parameters, pages retrieved, date window, and inclusion/exclusion decisions. Run separate windows for the December 2025–January 2026 initial wave, later 2026 childcare controversies, and older/newer court-documented Feeding Our Future events.

Preserve a many-to-many content relationship table after **manual audiovisual** screening. Classify roles as allegation/original, amplification, neutral news, institutional response, owner/community response, correction/challenge, humor, and synthetic/fictional. Rhetorical stance and **claim veracity** are distinct fields.

### Specific synthetic-media finding

A video from January 2026 portraying a Somali man receiving a 30-year prison sentence and asking to be deported was **not real courtroom footage**. Lead Stories identified the YouTube clip and found it AI-generated. The original video's existence and its synthetic nature are distinct empirical observations; never label the fabricated scene a conviction.

Source: https://leadstories.com/hoax-alert/2026/01/fact-check-video-somali-sentenced-to-30-years-asking-to-be-deported-not-real.html

### Context and ethics

Minnesota regulators reported that nine child-care businesses examined after the viral allegations were operating as expected at the time of their checks, with children present at eight and the remaining center not yet open that day. That does not decide unrelated investigations or other court cases. https://www.mprnews.org/story/2026/01/04/somali-owned-child-care-centers-viral-video-operating-as-expected-investigators-say

Public videos may contain accusations about small immigrant-owned businesses and private individuals. Keep video-by-video identifying records in secured research storage, do not include names in this methods document, and do not download restricted private data. Have language-competent researchers develop/validate Somali, Amharic, and Afaan Oromo query variants before executing them.

Next step: conduct official YouTube API searches (script `cross_platform/collect_youtube.py`) with quota/credential controls, human content screening, claim verification, and systematic inclusion logging.
