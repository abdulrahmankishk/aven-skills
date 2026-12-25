#!/usr/bin/env python3
"""humanizer عربي — يمسك بصمات الكتابة الآلية في نص عربي.
  python3 marketing/19-humanizer-arabic/check_ar.py draft.txt [--fix]
المصدر: أنماط blader/humanizer (MIT) + بصمات عربية شائعة عندنا.
"""
import argparse, re, sys

TELLS = [
    (r"ليس فقط[^.،\n]{0,40}بل(?: أيضًا)?", "بناء «ليس فقط… بل» — إشارة آلية"),
    (r"(?:حاسم|محوري|جوهري|بالغ الأهمية|لا غنى عنه)", "كلمة تضخيم"),
    (r"(?:شامل|متكامل|سلس|قوي|فعّال)\s+(?:الحل|النظام|النهج|الإطار)", "صفة بيعية ملتصقة"),
    (r"(?:تعمّق|نغوص|نستكشف|نُسلّط الضوء|نُبرز أهمية)", "أفعال استعراضية"),
    (r"في عالم\s|في ظل\s|في خضم\s", "افتتاحية عامة"),
    (r"لا يقتصر الأمر على[^.،\n]{0,40}فحسب", "بناء تكرار"),
    (r"(?:—|–)", "شرطة طويلة"),
    (r"[“”‘’]", "علامات تنصيص منحنية"),
    (r"…", "نقاط حذف ثلاثية"),
    (r"\*\*[^*]{2,40}\*\*", "تغميق وسط النص"),
    (r"(?:ثلاث|3) (?:نقاط|خطوات|عناصر)\s*:", "تقسيم ثلاثي قسري"),
    (r"باختصار،|خلاصة القول،|في الختام،", "خاتمة مصطنعة"),
]
FILLER = [r"تجدر الإشارة", r"من الجدير بالذكر", r"على صعيد آخر", r"وفي السياق ذاته", r"لا شك أن"]

def check(text):
    hits = []
    for pat, why in TELLS + [(f, "حشو") for f in FILLER]:
        for m in re.finditer(pat, text):
            hits.append((m.start(), m.group(0)[:40], why))
    return sorted(hits)

ap = argparse.ArgumentParser(); ap.add_argument("file"); a = ap.parse_args()
t = open(a.file, encoding="utf-8").read()
h = check(t)
words = len(re.findall(r"\S+", t))
print(f"{a.file} — {words} كلمة — {len(h)} بصمة")
for pos, frag, why in h[:20]:
    print(f"  @{pos:<6} {frag!r:45} → {why}")
if not h: print("  ✅ مفيش بصمات من القايمة")
sys.exit(0 if not h else 1)
