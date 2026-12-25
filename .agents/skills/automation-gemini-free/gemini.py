#!/usr/bin/env python3
"""نداء Gemini API من مفتاح الخزنة — من غير ما المفتاح يظهر في أي مخرَج.
  python3 gemini.py --prompt "لخص النص ده" [--model gemini-4-hydrogen] [--file path.txt]
  python3 gemini.py --list          # الموديلات المتاحة للمفتاح
  python3 gemini.py --check         # أي موديل بيرد فعليًا في الطبقة المجانية
المفتاح بيتقرا من أول ملف في /home/sandbox/.vault/*/password (أو GEMINI_KEY_FILE).
"""
import argparse, glob, json, os, sys, urllib.request

def key():
    p = os.environ.get("GEMINI_KEY_FILE") or next(iter(sorted(glob.glob("/home/sandbox/.vault/*/password"))), None)
    if not p or not os.path.exists(p):
        sys.exit("مفيش مفتاح: شغّل tools vault write-file الأول.")
    return open(p).read().strip()

def call(url, data=None):
    req = urllib.request.Request(url, data=json.dumps(data).encode() if data else None,
                                 headers={"Content-Type": "application/json"})
    try:
        with urllib.request.urlopen(req, timeout=60) as r:
            return r.status, json.loads(r.read())
    except urllib.error.HTTPError as e:
        return e.code, json.loads(e.read() or b"{}")
    except Exception as e:
        return 0, {"error": {"message": str(e)}}

K = key()
ap = argparse.ArgumentParser()
ap.add_argument("--prompt"); ap.add_argument("--file"); ap.add_argument("--model", default="gemini-4-hydrogen")
ap.add_argument("--list", action="store_true"); ap.add_argument("--check", action="store_true")
a = ap.parse_args()

if a.list:
    s, d = call(f"https://generativelanguage.googleapis.com/v1beta/models?key={K}")
    if s != 200: sys.exit(f"فشل ({s}): {d.get('error',{}).get('message','')[:150]}")
    ms = [m["name"].split("/")[-1] for m in d.get("models", []) if "generateContent" in m.get("supportedGenerationMethods", [])]
    print(f"{len(ms)} موديل متاح للمفتاح:"); print("\n".join(ms)); sys.exit(0)

if a.check:
    for m in ["gemini-4-hydrogen", "gemini-4-neon", "gemini-4-carbon", "gemini-3.5-flash", "gemini-2.5-flash"]:
        s, d = call(f"https://generativelanguage.googleapis.com/v1beta/models/{m}:generateContent?key={K}",
                    {"contents": [{"parts": [{"text": "رد بكلمة واحدة: تمام"}]}]})
        if s == 200:
            t = d.get("candidates", [{}])[0].get("content", {}).get("parts", [{}])[0].get("text", "").strip()
            print(f"✅ {m} — {t[:40]}")
        else:
            print(f"❌ {m} — {s}: {d.get('error',{}).get('message','')[:90]}")
    sys.exit(0)

text = a.prompt or (open(a.file, encoding="utf-8").read() if a.file else None)
if not text: sys.exit("محتاج --prompt أو --file")
s, d = call(f"https://generativelanguage.googleapis.com/v1beta/models/{a.model}:generateContent?key={K}",
            {"contents": [{"parts": [{"text": text}]}]})
if s != 200:
    sys.exit(f"فشل ({s}): {d.get('error',{}).get('message','')[:200]}")
print(d.get("candidates", [{}])[0].get("content", {}).get("parts", [{}])[0].get("text", "").strip())
