# Telegram source discovery and permission-gated qualitative intake

**UW CIP Minnesota narrative study · 27 October 2026**

The research workbook \`Minnesota_Cross_Platform_Telegram_Research_Master_2026-10-27.xlsx\` extends the 83-record TikTok and 31-lead YouTube datasets. It retains both original datasets and adds **seven Telegram sheets**: dashboard, channel-page leads, public-post intake, live-event register, cross-platform links, search audit and coding guide.

Current findings: **eight search-indexed public Telegram channel-page leads; zero individually verified/permission-cleared messages; zero verified Telegram-to-TikTok/YouTube matches; zero verified livestreams.** This is not a representative Telegram sample. English-language and search-engine-indexed political channels are overrepresented, and private immigrant-community communications are deliberately excluded.

**No raw Telegram observations or identifiers have been committed to GitHub.** The workbook remains a secured local research artifact.

## Evidence and research protocol

1. Begin with *public channel-page discovery*, retaining indexed source page URLs, search phrase, retrieval date, theme, narrative role, access method, selection bias and review status. An indexed channel page is **not** a verified individual post.
2. For any item-level observation, obtain the appropriate research ethics determination and explicit documented content permission. Never collect private chats, private or invite-only groups, member lists, subscriber IDs, private contact data or bulk exports.
3. One unique channel-message permalink, where permitted, corresponds to one coded post. Telegram events/livestreams have their own event table. Record format (text, photo, video, audio, voice, document, poll, link, mixed or live), origin/forward relationships, stance, language, and separate claim-verification status.
4. Distinguish Minnesota December 2025 daycare allegations from documented Feeding Our Future legal cases and later news, as in the existing project's codebook. Ethnicized words are search/claim language, not statements of fact about communities.
5. Document original source credit and a reproducible audiovisual match before calling a relationship a repost. Shared topic, creator identity or timing alone does not prove diffusion.
6. Validate Somali, Amharic and Afaan Oromo search phrases with language-competent researchers; do not improvise translations. Assess risks of inadvertent identification or stigmatization.
7. Telegram public-channel views are approximate and include forwarded-copy views and can count repeats. They are not comparable directly to TikTok or YouTube views.

## Critical platform restrictions

Telegram's [Content Licensing Terms](https://telegram.org/tos/content-licensing) limit platform content access and ban harvesting/aggregation for AI model development or validation absent specific consent. Its [Bot Developer Terms](https://telegram.org/tos/bot-developers) prohibit bots that scrape public channel/group contents or create large datasets. API availability does **not** confer a research scraping license. See also [API terms](https://core.telegram.org/api/terms) and [channel FAQ](https://telegram.org/faq_channels).

Accordingly this directory **does not implement any Telegram crawler, bot harvester, Telethon history scraper, media downloader or chat export workflow**.

## Optional offline tool (no Telegram network access)

\`telegram_public_intake.py\` only validates already authorized, researcher-supplied CSV observations. It rejects invite and internal chat links, missing consent/license or ethics-review basis, and creates a local deduplicated coded dataset in \`secure_data/\` (ignored by Git). It does not access Telegram.

\`\`\`bash
python cross_platform/telegram_public_intake.py --input secure_data/approved_telegram_observations.csv
\`\`\`

Use [the empty intake template](telegram_approved_intake_template.csv) to prepare records only when research review and permissions permit. No permission checkbox in software establishes lawful access or substitutes for ethics review.
