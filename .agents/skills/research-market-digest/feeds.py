#!/usr/bin/env python3
"""ملخص أخبار من مصادر RSS مجانية — أساس النشرة الأسبوعية.

  python3 feeds.py --out digest.md
عدّل FEEDS بالمصادر اللي تهمه (اقتصاد، عقارات، أخبار مصر).
"""
import argparse
import datetime as dt
import feedparser

FEEDS = [
    ("BBC عربي — اقتصاد", "https://feeds.bbci.co.uk/arabic/business/rss.xml"),
    ("BBC عربي — الرئيسية", "https://feeds.bbci.co.uk/arabic/rss.xml"),
    ("Enterprise Egypt", "https://enterprise.press/feed/"),
]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", default="digest.md")
    ap.add_argument("--per-feed", type=int, default=5)
    a = ap.parse_args()
    lines = [f"# ملخص السوق — {dt.date.today().isoformat()}\n"]
    total = 0
    for name, url in FEEDS:
        try:
            f = feedparser.parse(url)
        except Exception as e:
            lines.append(f"## {name}\n- فشل التحميل: {e}\n")
            continue
        entries = f.entries[:a.per_feed]
        if not entries:
            lines.append(f"## {name}\n- مفيش عناصر (المصدر ممكن يكون متغير)\n")
            continue
        lines.append(f"## {name}")
        for e in entries:
            lines.append(f"- [{e.get('title','')}]({e.get('link','')})")
            total += 1
        lines.append("")
    open(a.out, "w").write("\n".join(lines))
    print(f"{a.out} · {total} خبر من {len(FEEDS)} مصادر")


if __name__ == "__main__":
    main()
