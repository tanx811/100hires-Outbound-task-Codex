#!/usr/bin/env python3
"""Collect public LinkedIn post metadata for the outbound research project.

This script uses search-result pages only for URL discovery, then fetches
individual public LinkedIn post pages. Raw fetched descriptions are written to
work/raw-linkedin/, which is intentionally ignored by Git. Public research files
should use links, dates, short excerpts, and paraphrased notes.
"""

from __future__ import annotations

import html
import json
import re
import time
import urllib.parse
from dataclasses import dataclass, field
from pathlib import Path

import requests


@dataclass
class Expert:
    slug: str
    name: str
    profile: str
    queries: list[str]
    seeds: list[str] = field(default_factory=list)


EXPERTS = [
    Expert(
        "alex-berman",
        "Alex Berman",
        "https://www.linkedin.com/in/alexanderberman/",
        [
            "site:linkedin.com/posts/alexanderberman cold email",
            "site:linkedin.com/posts/alexanderberman outbound",
            "site:linkedin.com/posts/alexanderberman AI cold emails",
        ],
        [
            "https://www.linkedin.com/posts/alexanderberman_i-built-an-ai-that-writes-perfect-cold-emails-activity-7313225776525414400-037B",
            "https://www.linkedin.com/posts/alexanderberman_when-i-get-a-cold-email-my-first-thought-activity-7304874931748585472-AAMH",
            "https://www.linkedin.com/posts/alexanderberman_i-follow-every-cold-email-guru-in-the-space-activity-7264450005690662912-p-Dy",
        ],
    ),
    Expert(
        "jason-bay",
        "Jason Bay",
        "https://www.linkedin.com/in/jasondbay/",
        [
            "site:linkedin.com/posts/jasondbay cold email",
            "site:linkedin.com/posts/jasondbay outbound prospecting",
            "site:linkedin.com/posts/jasondbay sales prospecting",
        ],
        [
            "https://www.linkedin.com/posts/jasondbay_ai-generated-cold-emails-activity-7161343851473870850-sqPo",
            "https://www.linkedin.com/posts/jasondbay_sales-prospecting-outbound-activity-7118206306963832833-XttI",
            "https://www.linkedin.com/posts/jasondbay_sales-prospecting-outbound-activity-7117842311606067202-LCPH",
        ],
    ),
    Expert(
        "josh-braun",
        "Josh Braun",
        "https://www.linkedin.com/in/josh-braun/",
        [
            "site:linkedin.com/posts josh braun cold email",
            "site:linkedin.com/posts josh braun prospecting",
            "site:linkedin.com/posts josh braun sales",
        ],
    ),
    Expert(
        "morgan-ingram",
        "Morgan J. Ingram",
        "https://www.linkedin.com/in/morganjingram/",
        [
            "site:linkedin.com/posts/morganjingram cold calling",
            "site:linkedin.com/posts/morganjingram SDR",
            "site:linkedin.com/posts/morganjingram sales",
        ],
        [
            "https://www.linkedin.com/posts/morganjingram_yeah-but-im-just-an-sdr-every-time-activity-7135983231937495040-7Bxy",
            "https://www.linkedin.com/posts/morganjingram_cold-calling-tip-when-you-have-nailed-activity-6802942129858473984-SeDy",
        ],
    ),
    Expert(
        "florin-tatulea",
        "Florin Tatulea",
        "https://www.linkedin.com/in/florintatulea/",
        [
            "site:linkedin.com/posts/florintatulea cold email",
            "site:linkedin.com/posts/florintatulea outbound",
            "site:linkedin.com/posts/florintatulea deliverability",
        ],
        [
            "https://www.linkedin.com/posts/florintatulea_outbound-coldemail-deliverability-activity-7313577240380784640-Dp05",
            "https://www.linkedin.com/posts/florintatulea_sales-outbound-prospecting-activity-7083447679103488001-lsEg",
            "https://www.linkedin.com/posts/florintatulea_sales-outbound-email-activity-6953805388190273536-9eO9",
        ],
    ),
    Expert(
        "will-allred",
        "Will Allred",
        "https://www.linkedin.com/in/williamallred/",
        [
            "site:linkedin.com/posts/williamallred cold email",
            "site:linkedin.com/posts/williamallred personalization",
            "site:linkedin.com/posts/williamallred lavender",
        ],
        [
            "https://www.linkedin.com/posts/williamallred_just-gave-this-cold-email-love-on-a-webinar-activity-7245149420088889344-YD_e",
            "https://www.linkedin.com/posts/williamallred_lets-review-a-cold-email-i-sent-id-never-activity-7241420692619948032-jvbk",
            "https://www.linkedin.com/posts/williamallred_in-30-seconds-heres-cold-email-personalization-activity-7239610718734483456-m4Hl",
        ],
    ),
    Expert(
        "kyle-coleman",
        "Kyle Coleman",
        "https://www.linkedin.com/in/kyletcoleman/",
        [
            "site:linkedin.com/posts/kyletcoleman prospecting",
            "site:linkedin.com/posts/kyletcoleman outbound",
            "site:linkedin.com/posts/kyletcoleman AI sales",
            "site:linkedin.com/posts/kyle-coleman prospecting",
        ],
    ),
    Expert(
        "belal-batrawy",
        "Belal Batrawy",
        "https://www.linkedin.com/in/belalbatrawy/",
        [
            "site:linkedin.com/posts/belalbatrawy cold calling",
            "site:linkedin.com/posts/belalbatrawy sales",
            "site:linkedin.com/posts/belal-batrawy cold call",
        ],
    ),
    Expert(
        "leslie-venetz",
        "Leslie Venetz",
        "https://www.linkedin.com/in/leslievenetz/",
        [
            "site:linkedin.com/posts/leslievenetz cold email",
            "site:linkedin.com/posts/leslievenetz sales",
            "site:linkedin.com/posts/leslievenetz outbound",
        ],
    ),
    Expert(
        "jed-mahrle",
        "Jed Mahrle",
        "https://www.linkedin.com/in/outboundsales/",
        [
            "site:linkedin.com/posts/jedmahrle prospecting",
            "site:linkedin.com/posts/jedmahrle cold email",
            "site:linkedin.com/posts/outboundsales jed mahrle",
            "site:linkedin.com/posts/outboundsales prospecting cold email",
        ],
        [
            "https://www.linkedin.com/posts/outboundsales_sales-prospecting-ai-activity-7084537910284185600-91LA",
            "https://www.linkedin.com/posts/outboundsales_sales-ai-prospecting-activity-7079075076221906944-ihIP",
            "https://www.linkedin.com/posts/outboundsales_sales-email-prospecting-activity-6778318451334283265-pP4C",
            "https://www.linkedin.com/posts/outboundsales_this-is-exactly-how-i-book-meetings-using-activity-6958385739269095424-XVwr",
            "https://www.linkedin.com/posts/outboundsales_sales-activity-6977961311422873601-LWSD",
        ],
    ),
]


HEADERS = {
    "User-Agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/125.0 Safari/537.36"
}


def clean_url(url: str) -> str:
    url = html.unescape(url)
    if "url?q=" in url:
        parsed = urllib.parse.urlparse(url)
        qs = urllib.parse.parse_qs(parsed.query)
        url = qs.get("url", qs.get("q", [url]))[0]
    url = url.split("&trk=")[0].split("?trk=")[0]
    return url.rstrip(").,;")


def discover_urls(query: str) -> list[str]:
    url = "https://search.brave.com/search?q=" + urllib.parse.quote(query)
    response = requests.get(url, headers=HEADERS, timeout=25)
    response.raise_for_status()
    text = html.unescape(response.text)
    urls = []
    for found in re.findall(r"https://www\.linkedin\.com/posts/[^\s\"<>]+", text):
        link = clean_url(found)
        if link not in urls:
            urls.append(link)
    return urls


def activity_date_from_url(url: str) -> str:
    match = re.search(r"activity-(\d+)", url)
    if not match:
        return ""
    timestamp_ms = int(match.group(1)) >> 22
    return time.strftime("%Y-%m-%d", time.gmtime(timestamp_ms / 1000))


def extract_jsonld(text: str) -> dict:
    for block in re.findall(r'<script type="application/ld\+json">\s*(.*?)\s*</script>', text, re.S):
        try:
            data = json.loads(block)
        except json.JSONDecodeError:
            continue
        if isinstance(data, dict) and data.get("@type") in {"VideoObject", "SocialMediaPosting", "Article"}:
            return data
    return {}


def extract_meta(text: str, name: str) -> str:
    patterns = [
        rf'<meta name="{re.escape(name)}" content="([^"]*)"',
        rf'<meta property="{re.escape(name)}" content="([^"]*)"',
    ]
    for pattern in patterns:
        match = re.search(pattern, text, re.S)
        if match:
            return html.unescape(match.group(1)).strip()
    return ""


def fetch_post(url: str) -> dict:
    response = requests.get(url, headers=HEADERS, timeout=30)
    response.raise_for_status()
    text = response.text
    data = extract_jsonld(text)
    description = data.get("articleBody") or data.get("description") or extract_meta(text, "og:description") or extract_meta(text, "description")
    title = data.get("name") or data.get("headline") or extract_meta(text, "og:title") or extract_meta(text, "twitter:title")
    creator = data.get("creator") or data.get("author", {})
    if isinstance(creator, dict):
        creator_name = creator.get("name", "")
    else:
        creator_name = ""
    stats = data.get("interactionStatistic", [])
    if isinstance(stats, dict):
        stats = [stats]
    return {
        "url": url,
        "activity_date": activity_date_from_url(url),
        "date_published": data.get("datePublished") or data.get("uploadDate") or "",
        "title": html.unescape(str(title)).strip(),
        "creator": creator_name,
        "description": html.unescape(str(description)).strip(),
        "comment_count": data.get("commentCount", ""),
        "interaction_statistics": stats,
        "jsonld_type": data.get("@type", ""),
    }


def main() -> None:
    out_dir = Path("work/raw-linkedin")
    out_dir.mkdir(parents=True, exist_ok=True)
    manifest = {}

    for expert in EXPERTS:
        urls = list(expert.seeds)
        for query in expert.queries:
            try:
                for found in discover_urls(query):
                    if found not in urls:
                        urls.append(found)
            except Exception as exc:  # noqa: BLE001 - keep collection moving.
                print(f"search failed for {expert.name}: {query}: {exc}")
            time.sleep(0.7)

        records = []
        for url in urls[:12]:
            try:
                record = fetch_post(url)
                records.append(record)
                print(f"fetched {expert.slug}: {record['activity_date']} {record['title'][:70]}")
            except Exception as exc:  # noqa: BLE001 - keep collection moving.
                records.append({"url": url, "error": f"{type(exc).__name__}: {exc}", "activity_date": activity_date_from_url(url)})
                print(f"failed {expert.slug}: {url}: {exc}")
            time.sleep(0.5)

        records.sort(key=lambda item: item.get("date_published") or item.get("activity_date") or "", reverse=True)
        payload = {
            "expert": expert.name,
            "profile": expert.profile,
            "records": records,
        }
        (out_dir / f"{expert.slug}.json").write_text(json.dumps(payload, indent=2, ensure_ascii=False), encoding="utf-8")
        manifest[expert.slug] = {
            "expert": expert.name,
            "profile": expert.profile,
            "record_count": len(records),
            "successful_records": sum(1 for record in records if not record.get("error")),
        }

    (out_dir / "manifest.json").write_text(json.dumps(manifest, indent=2, ensure_ascii=False), encoding="utf-8")


if __name__ == "__main__":
    main()
