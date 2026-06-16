# Cold Outreach Pipeline for B2B SaaS

This repository is a research project for building a future playbook on **cold outreach pipeline for B2B SaaS**.

I chose this topic because it is specific enough to become operational: ICP definition, account prioritization, buying triggers, cold email, cold calling, sequencing, deliverability, AI-assisted research, and pipeline measurement all fit into one workflow.

## What I Collected

- 10 practitioner experts with source links and annotations in [`research/sources.md`](research/sources.md).
- 10 YouTube/video source records in [`research/youtube-transcripts/`](research/youtube-transcripts/).
- 10 LinkedIn/public-post collection files in [`research/linkedin-posts/`](research/linkedin-posts/), including 19 verified public LinkedIn post records across 6 experts.
- Collection-method notes in [`research/other/collection-method.md`](research/other/collection-method.md).
- A reproducible caption-fetch script at [`scripts/fetch_youtube_transcripts.py`](scripts/fetch_youtube_transcripts.py).

## Expert Set

The selected experts are:

1. Alex Berman
2. Jason Bay
3. Josh Braun
4. Morgan J. Ingram
5. Florin Tatulea
6. Will Allred
7. Kyle Coleman
8. Belal Batrawy
9. Leslie Venetz
10. Jed Mahrle

I selected them because they are operators, trainers, founders, or GTM practitioners whose public material focuses on doing outbound rather than generic commentary. Together, they cover cold email copy, prospect psychology, SDR execution, cold calling, personalization, intent-based selling, AI-assisted prospecting, and targeted outbound strategy.

## Tooling And Collection Status

The project uses `youtube-transcript-api` as the free transcript/caption collection method:

```bash
python3 -m pip install --target work/vendor youtube-transcript-api requests
python3 scripts/fetch_youtube_transcripts.py
```

During collection, YouTube metadata retrieval succeeded for all 10 selected videos. The full caption fetch initially worked during candidate verification, but the later scripted run hit YouTube `IpBlocked` responses. The script now records per-source status and writes raw JSON to `work/raw-transcripts/`, which is ignored by Git.

LinkedIn profile/activity pages returned HTTP `999`, but individual public post pages exposed metadata. I collected verified post records for Alex Berman, Jason Bay, Morgan J. Ingram, Florin Tatulea, Will Allred, and Jed Mahrle; Josh Braun, Kyle Coleman, Belal Batrawy, and Leslie Venetz still need authenticated LinkedIn review for exact recent post text.

## Repo Structure

```text
research/
  sources.md
  linkedin-posts/
  youtube-transcripts/
  other/
scripts/
  fetch_youtube_transcripts.py
```

## Current Limitations

- Raw full transcripts are not committed. The repo stores metadata, source records, and collection status.
- Four LinkedIn authors require authenticated review for exact latest post text because their public post URLs were not exposed by unauthenticated search/activity-page collection.
- Rerunning the transcript script from a non-blocked network should populate `work/raw-transcripts/manifest.json` and one raw JSON file per selected video.
