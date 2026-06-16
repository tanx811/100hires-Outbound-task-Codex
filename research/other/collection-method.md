# Collection Method

Collection date: **2026-06-15**

## Topic Selection

I selected **cold outreach pipeline for B2B SaaS** because it can support a concrete playbook later. The topic naturally breaks into pipeline stages: ICP, account selection, triggers, messaging, cold email, cold calling, sequencing, deliverability, measurement, and rep workflow.

## YouTube Collection

Tools used:

- YouTube search result pages to discover candidate videos.
- YouTube watch-page metadata for exact titles, channels, and publish dates.
- `youtube-transcript-api==1.2.4` installed into `work/vendor/`.
- `scripts/fetch_youtube_transcripts.py` to fetch captions into `work/raw-transcripts/`.

Result:

- Video metadata collection succeeded for all 10 selected experts.
- Caption fetches were blocked by YouTube during the full scripted run with `IpBlocked`.
- The script now records per-source status instead of aborting when YouTube blocks caption requests.
- Raw caption JSON is ignored by Git to avoid committing large raw transcript dumps and to keep the public repo focused on source inventory and research notes.

## LinkedIn/Public Post Collection

Tools used:

- Direct LinkedIn profile/activity requests.
- Brave Search static HTML queries for `site:linkedin.com/posts`.
- LinkedIn activity ID timestamp decoding: `activity_id >> 22` gives an approximate UTC millisecond timestamp for the post.
- Public LinkedIn individual post pages, parsed with `scripts/collect_linkedin_posts.py`.

Result:

- Direct LinkedIn requests returned HTTP `999`, which is LinkedIn's anti-bot response for unauthenticated access.
- Individual public LinkedIn post pages exposed metadata for 19 posts across 6 experts: Alex Berman, Jason Bay, Morgan J. Ingram, Florin Tatulea, Will Allred, and Jed Mahrle.
- The `outboundsales` public post URLs were verified as Jed Mahrle-authored posts through LinkedIn page metadata.
- For Josh Braun, Kyle Coleman, Belal Batrawy, and Leslie Venetz, the repo records authenticated manual-review targets rather than claiming unverified post text.
- To avoid republishing long copyrighted posts, the committed author files include post URLs, dates, public titles, comment counts, short excerpts, and paraphrased research notes. Full raw metadata is kept in `work/raw-linkedin/`, which is ignored by Git.

## Reproducibility

Run:

```bash
python3 -m pip install --target work/vendor youtube-transcript-api requests
python3 scripts/fetch_youtube_transcripts.py
python3 scripts/collect_linkedin_posts.py
```

Expected raw output:

```text
work/raw-transcripts/<expert-slug>.json
work/raw-transcripts/manifest.json
work/raw-linkedin/<expert-slug>.json
work/raw-linkedin/manifest.json
```
