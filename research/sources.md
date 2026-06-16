# Sources

Topic: **Cold outreach pipeline for B2B SaaS**

Collection date: **2026-06-15**

The expert set favors practitioners who operate, sell, advise, or build tools around outbound systems. I chose people whose public work covers practical pipeline mechanics: list building, relevance, offers, personalization, cold email, cold calling, AI-assisted prospecting, deliverability, and SDR execution.

## Expert Index

| Expert | Why this expert belongs | Primary video source | Published | LinkedIn/public-post collection |
| --- | --- | --- | --- | --- |
| Alex Berman | Cold email practitioner and operator with a long-running YouTube channel focused on outbound and lead generation. | [The Insane Psychology Behind Cold Email](https://www.youtube.com/watch?v=8gi8tCb3Q4I) | 2026-05-20 | [alex-berman.md](linkedin-posts/alex-berman.md) |
| Jason Bay | Founder of Outbound Squad; specializes in outbound prospecting systems and sales messaging. | [The Cold Email Strategy That Actually Books Meetings in 2025](https://www.youtube.com/watch?v=DAz7BegV-RE) | 2025-07-01 | [jason-bay.md](linkedin-posts/jason-bay.md) |
| Josh Braun | Sales trainer known for practical prospecting and low-pressure sales messaging. | [Cold Emailing 101 - Book Meetings With Emails](https://www.youtube.com/watch?v=nih-QUoidBM) | 2023-03-22 | [josh-braun.md](linkedin-posts/josh-braun.md) |
| Morgan J. Ingram | SDR and outbound sales educator focused on cold calling, rep execution, and pipeline creation. | [Cold Call Teardown with Morgan Ingram](https://www.youtube.com/watch?v=wtcE6CbNix4) | 2024-12-06 | [morgan-ingram.md](linkedin-posts/morgan-ingram.md) |
| Florin Tatulea | Sales development leader with practical material on intent-based outbound and email deliverability. | [How to Use Intent-Based Selling for Huge Sales Development Success](https://www.youtube.com/watch?v=YYZUVbMbln8) | 2024-10-17 | [florin-tatulea.md](linkedin-posts/florin-tatulea.md) |
| Will Allred | Co-founder of Lavender; works directly on cold email quality, personalization, and email coaching. | [Will Allred's Cold Email Personalization MASTERCLASS](https://www.youtube.com/watch?v=sVURh0OkNzM) | 2023-11-10 | [will-allred.md](linkedin-posts/will-allred.md) |
| Kyle Coleman | Revenue and AI GTM operator; useful for executive prospecting and AI-assisted outbound workflows. | [How to Use AI for Prospecting Executives](https://www.youtube.com/watch?v=7OdRu6_YqGc) | 2024-11-26 | [kyle-coleman.md](linkedin-posts/kyle-coleman.md) |
| Belal Batrawy | Outbound sales practitioner with tactical material on cold calls, discovery, and rep behavior. | [Why you should hang up first in cold calls with Belal Batrawy](https://www.youtube.com/watch?v=7xVk6FVwIkY) | 2023-03-23 | [belal-batrawy.md](linkedin-posts/belal-batrawy.md) |
| Leslie Venetz | B2B sales strategist who publishes practical cold email and outbound strategy content. | [How to Master Cold Email Outreach Using the 1-10-100 Rule](https://www.youtube.com/watch?v=iVOM_FozO1o) | 2026-02-13 | [leslie-venetz.md](linkedin-posts/leslie-venetz.md) |
| Jed Mahrle | Prospecting and outbound operator whose recent material focuses on targeted cold email strategy. | [The NEW Targeted Cold Email Strategy for 2026](https://www.youtube.com/watch?v=-hDZMFDkMdc) | 2026-05-14 | [jed-mahrle.md](linkedin-posts/jed-mahrle.md) |

## Collection Notes

- YouTube metadata was collected from public watch pages and is mirrored in the per-video files under `research/youtube-transcripts/`.
- A reproducible caption-fetch script is included at `scripts/fetch_youtube_transcripts.py`.
- The free `youtube-transcript-api` package initially worked during candidate verification, then YouTube returned `IpBlocked` during the full collection run. Raw transcript output is intentionally ignored at `work/raw-transcripts/`; rerunning the script from a non-blocked network will populate it.
- Public LinkedIn post URLs were discovered with search-result pages and fetched from individual public LinkedIn post pages. The repo now includes 19 verified public LinkedIn post records across 6 experts. Profile/activity pages still returned HTTP `999`, so Josh Braun, Kyle Coleman, Belal Batrawy, and Leslie Venetz need authenticated review for exact recent post text.
