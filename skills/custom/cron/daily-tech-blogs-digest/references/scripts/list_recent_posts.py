#!/usr/bin/env python3
"""List recent posts for every digest source and flag the ones already covered.

Each source is handled independently: a failure is reported in that source's
`error` field and never stops the others. Output is JSON on stdout.
"""
import argparse
import datetime as dt
import email.utils
import html
import json
import re
import subprocess
from pathlib import Path
from urllib.parse import urljoin

TAIPEI = dt.timezone(dt.timedelta(hours=8))
GOOGLE_DEV_LIMIT = 12
SOURCES = [
    ("NVIDIA Developer Blog", "feed", "https://developer.nvidia.com/blog/feed/"),
    ("Google Research", "feed", "https://research.google/blog/rss/"),
    ("Google Developers Blog", "google_dev", "https://developers.googleblog.com/feeds/posts/default"),
    ("OpenAI News", "feed", "https://openai.com/news/rss.xml"),
    ("Meta Newsroom", "feed", "https://about.fb.com/news/feed/"),
    ("Apple Machine Learning Research", "feed", "https://machinelearning.apple.com/rss.xml"),
    ("Anthropic Engineering", "anthropic", "https://www.anthropic.com/engineering"),
]


def fetch(url):
    result = subprocess.run(
        ["curl", "-fsSL", "--compressed", "--retry", "2", "--max-time", "30", "-A", "Mozilla/5.0", url],
        capture_output=True,
    )
    if result.returncode:
        raise RuntimeError(result.stderr.decode(errors="replace").strip() or "curl failed")
    return result.stdout.decode("utf-8", errors="replace")


def clean(text):
    text = re.sub(r"<!\[CDATA\[(.*?)\]\]>", r"\1", text, flags=re.S)
    return " ".join(html.unescape(re.sub(r"<[^>]+>", "", text)).split())


def parse_date(text):
    """Return (Taipei date, ISO text). Date-only values are kept as they are."""
    text = text.strip()
    match = re.fullmatch(r"([A-Za-z]{3})[a-z]*\.? (\d{1,2}), (\d{4})", text)
    if match:
        day = dt.datetime.strptime(" ".join(match.groups()), "%b %d %Y").date()
        return day, day.isoformat()
    if re.match(r"\d{4}-", text):
        stamp = dt.datetime.fromisoformat(text.replace("Z", "+00:00"))
    else:
        stamp = email.utils.parsedate_to_datetime(text)
    if stamp.tzinfo is None:
        stamp = stamp.replace(tzinfo=dt.timezone.utc)
    stamp = stamp.astimezone(TAIPEI)
    return stamp.date(), stamp.isoformat()


def parse_feed(body, _url):
    for block in re.findall(r"<(?:item|entry)\b.*?</(?:item|entry)>", body, re.S):
        title = re.search(r"<title[^>]*>(.*?)</title>", block, re.S)
        link = (
            re.search(r"<link>(.*?)</link>", block, re.S)
            or re.search(r'<link\b(?=[^>]*rel="alternate")[^>]*href="([^"]+)"', block)
            or re.search(r'<link\b[^>]*href="([^"]+)"', block)
        )
        # Embargoed posts can carry an old <published>, so the newest date wins.
        dates = re.findall(r"<(?:pubDate|published|updated)>(.*?)</", block, re.S)
        if title and link and dates:
            yield clean(title[1]), clean(link[1]), max(map(parse_date, dates))


def parse_google_dev(body, _url):
    # This feed has no dates, so read them from the newest article pages.
    for block in re.findall(r"<item>.*?</item>", body, re.S)[:GOOGLE_DEV_LIMIT]:
        title = re.search(r"<title>(.*?)</title>", block, re.S)
        link = clean(re.search(r"<link>(.*?)</link>", block, re.S)[1])
        date = re.search(r'"datePublished":\s*"([^"]+)"', fetch(link))
        if not date:
            raise RuntimeError(f"no datePublished in {link}")
        day = dt.date.fromisoformat(date[1][:10])
        yield clean(title[1]), link, (day, day.isoformat())


def parse_anthropic(body, url):
    for block in re.findall(r"<article\b.*?</article>", body, re.S):
        date = re.search(r"<time[^>]*>(.*?)</time>", block, re.S)
        link = re.search(r'<a\b[^>]*href="([^"]+)"[^>]*>(.*?)</a>', block, re.S)
        if date and link:
            yield clean(link[2]), urljoin(url, link[1]), parse_date(date[1])


PARSERS = {"feed": parse_feed, "google_dev": parse_google_dev, "anthropic": parse_anthropic}


def covered_urls(directory, today):
    urls = set()
    for path in directory.glob("*.md"):
        # Today's own file must not hide posts when the digest is regenerated.
        if today.isoformat() not in path.name:
            urls.update(u.rstrip("/") for u in re.findall(r"https?://[^\s)>\]]+", path.read_text()))
    return urls


def collect(kind, url, start, covered):
    posts, oldest = {}, None
    for title, link, (day, stamp) in PARSERS[kind](fetch(url), url):
        oldest = min(oldest or day, day)
        if day >= start:
            posts[link.rstrip("/")] = {
                "title": title,
                "url": link,
                "published": stamp,
                "covered": link.rstrip("/") in covered,
            }
    if oldest is None:
        raise RuntimeError("no posts parsed; the page or feed format may have changed")
    return {
        "posts": sorted(posts.values(), key=lambda p: p["published"], reverse=True),
        # The listing ended inside the window, so older posts may be missing.
        "truncated": oldest >= start,
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--date", type=dt.date.fromisoformat, default=dt.datetime.now(TAIPEI).date())
    parser.add_argument("--days", type=int, default=7)
    parser.add_argument("--digests", type=Path, default=Path.home() / "Desktop/daily/tech")
    args = parser.parse_args()

    start = args.date - dt.timedelta(days=args.days)
    covered = covered_urls(args.digests, args.date)
    sources = []
    for name, kind, url in SOURCES:
        entry = {"source": name, "fetched": url}
        try:
            entry.update(collect(kind, url, start, covered))
        except Exception as error:  # one broken source must not stop the rest
            entry["error"] = str(error)
        sources.append(entry)
    print(json.dumps({"since": start.isoformat(), "sources": sources}, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
