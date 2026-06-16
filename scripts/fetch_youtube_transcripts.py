#!/usr/bin/env python3
"""Fetch raw YouTube captions for the selected cold-outreach research sources.

Usage:
  python3 scripts/fetch_youtube_transcripts.py

Dependencies:
  python3 -m pip install --target work/vendor youtube-transcript-api requests

Raw transcripts are written to work/raw-transcripts/, which is intentionally
ignored by Git. The public research files in research/youtube-transcripts/
contain source metadata and paraphrased transcript-derived notes.
"""

from __future__ import annotations

import json
import re
import sys
from dataclasses import dataclass
from html import unescape
from pathlib import Path

sys.path.insert(0, str(Path("work/vendor").resolve()))

import requests
from youtube_transcript_api import YouTubeTranscriptApi


@dataclass(frozen=True)
class Source:
    slug: str
    expert: str
    video_id: str
    expected_title: str

    @property
    def url(self) -> str:
        return f"https://www.youtube.com/watch?v={self.video_id}"


SOURCES = [
    Source("alex-berman", "Alex Berman", "8gi8tCb3Q4I", "The Insane Psychology Behind Cold Email"),
    Source("jason-bay", "Jason Bay", "DAz7BegV-RE", "The Cold Email Strategy That Actually Books Meetings in 2025"),
    Source("josh-braun", "Josh Braun", "nih-QUoidBM", "Cold Emailing 101 - Book Meetings With Emails"),
    Source("morgan-ingram", "Morgan J. Ingram", "wtcE6CbNix4", "Cold Call Teardown with Morgan Ingram"),
    Source("florin-tatulea", "Florin Tatulea", "YYZUVbMbln8", "How to Use Intent-Based Selling for Huge Sales Development Success"),
    Source("will-allred", "Will Allred", "sVURh0OkNzM", "Will Allred's Cold Email Personalization MASTERCLASS"),
    Source("kyle-coleman", "Kyle Coleman", "7OdRu6_YqGc", "How to Use AI for Prospecting Executives"),
    Source("belal-batrawy", "Belal Batrawy", "7xVk6FVwIkY", "Why you should hang up first in cold calls with Belal Batrawy"),
    Source("leslie-venetz", "Leslie Venetz", "iVOM_FozO1o", "How to Master Cold Email Outreach Using the 1-10-100 Rule"),
    Source("jed-mahrle", "Jed Mahrle", "-hDZMFDkMdc", "The NEW Targeted Cold Email Strategy for 2026"),
]


def page_metadata(video_id: str) -> dict[str, str]:
    response = requests.get(
        f"https://www.youtube.com/watch?v={video_id}",
        headers={"User-Agent": "Mozilla/5.0"},
        timeout=30,
    )
    response.raise_for_status()
    html = response.text

    def match(pattern: str) -> str:
        found = re.search(pattern, html)
        return unescape(found.group(1)) if found else ""

    return {
        "title": match(r'<meta name="title" content="([^"]+)"'),
        "channel": match(r'"ownerChannelName":"([^"]+)"'),
        "published": (match(r'itemprop="datePublished" content="([^"]+)"') or match(r'"publishDate":"([^"]+)"'))[:10],
    }


def main() -> None:
    out_dir = Path("work/raw-transcripts")
    out_dir.mkdir(parents=True, exist_ok=True)
    api = YouTubeTranscriptApi()

    manifest = []
    for source in SOURCES:
        metadata = page_metadata(source.video_id)
        try:
            transcript = api.fetch(source.video_id, languages=["en"])
            snippets = [
                {"text": item.text, "start": item.start, "duration": item.duration}
                for item in transcript
            ]
            transcript_status = "ok"
            error = ""
        except Exception as exc:  # noqa: BLE001 - keep collection moving during API throttles.
            snippets = []
            transcript_status = "failed"
            error = f"{type(exc).__name__}: {exc}"

        record = {
            "expert": source.expert,
            "video_id": source.video_id,
            "url": source.url,
            "expected_title": source.expected_title,
            "metadata": metadata,
            "snippet_count": len(snippets),
            "transcript_status": transcript_status,
            "error": error,
            "transcript": snippets,
        }
        path = out_dir / f"{source.slug}.json"
        path.write_text(json.dumps(record, indent=2, ensure_ascii=False), encoding="utf-8")
        manifest.append({k: record[k] for k in ["expert", "video_id", "url", "expected_title", "metadata", "snippet_count", "transcript_status"]})
        print(f"wrote {path} ({transcript_status}, {len(snippets)} snippets)")

    (out_dir / "manifest.json").write_text(json.dumps(manifest, indent=2, ensure_ascii=False), encoding="utf-8")


if __name__ == "__main__":
    main()
