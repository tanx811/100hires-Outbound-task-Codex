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

Result:

- Direct LinkedIn requests returned HTTP `999`, which is LinkedIn's anti-bot response for unauthenticated access.
- Brave Search exposed public LinkedIn post URLs for Alex Berman, Jason Bay, Morgan J. Ingram, Florin Tatulea, Will Allred, and several query-related `outboundsales` posts.
- For Josh Braun, Kyle Coleman, Belal Batrawy, Leslie Venetz, and Jed Mahrle, the repo records authenticated manual-review targets rather than claiming unverified post text.

## Reproducibility

Run:

```bash
python3 -m pip install --target work/vendor youtube-transcript-api requests
python3 scripts/fetch_youtube_transcripts.py
```

Expected raw output:

```text
work/raw-transcripts/<expert-slug>.json
work/raw-transcripts/manifest.json
```
