---
name: agent-reach
description: Agent-Reach — إنترنت للـAgent: يوتيوب ·…
---

# Agent-Reach — إنترنت للـAgent: يوتيوب · GitHub · Reddit · Bilibili · X

**الحالة:** 📄 (مرجع — محتاج تثبيت محلي قبل الاستخدام)

## إيه هو
أداة CLI واحدة (Python) بتدي الـAgent وصول منظم لمواقع وبلاتفورمات، وبترجّع دايمًا نفس شكل JSON.
المستودع: https://github.com/Panniantong/Agent-Reach — **MIT** · الإصدار 1.6.3 · مجاني بالكامل.

## إمتى تستخدمها
- عايز تلخيص/ترانسكريبت فيديو يوتيوب أو Bilibili.
- عايز تقرا بوست أو ثريد من Reddit أو V2EX أو Xueqiu.
- عايز تبحث في GitHub أو تقرا صفحة ويب الـAgent نفسه مش قادر يوصلها.
- عايز تدخل على بلاتفورمات محتاجة تسجيل دخول (XiaoHongShu / Reddit / LinkedIn) — لكن شوف «الحدود» تحت.

## التثبيت (من غير pip)
```bash
uv tool install https://github.com/Panniantong/Agent-Reach/releases/latest/download/agent-reach.zip
agent-reach setup          # يفعّل القنوات الافتراضية ويحط نسخة من السكيل في ~/.agents/skills/agent-reach
agent-reach doctor         # يتأكد إن كل حاجة شغالة
```
⚠️ **متستخدمش `pip install agent-reach`** — الباكدج اللي على PyPI بنفس الاسم مشروع تاني خالص (التوثيق نفسه بيحذر من ده).

## الأوامر
```bash
agent-reach channels                 # القنوات والأكشنز والباراميترز (المصدر الحقيقي)
agent-reach youtube transcript <url> # ترانسكريبت فيديو
agent-reach bilibili search python   # بحث
agent-reach read <url>               # يقرا لينك بالقناة المناسبة
```
المخرجات كلها: `{schema_version, ok, channel, action, backend, items, meta, error}` — وأكواد الخطأ: `NEED_SETUP, NEED_LOGIN, UPSTREAM_BROKEN, TIMEOUT, RATE_LIMITED, NOT_FOUND, BAD_INPUT`.

## القنوات
- **افتراضي:** web · youtube · github · v2ex · bilibili
- **اختياري:** xiaohongshu · reddit · linkedin · boss · xueqiu · xiaoyuzhou
- **تجريبي:** twitter · facebook · instagram

## الحدود (مهمة)
- ❌ **قناة LinkedIn وقناة Instagram ممنوعتين عندنا** — سكرابينج LinkedIn وأتمتة إنستجرام ممنوعين على حساب صاحب المكتب، حتى لو الأداة بتقدر.
- القنوات اللي محتاجة تسجيل دخول: إحنا مش بنعمل حسابات ولا بندخل بيانات على حد. لو محتاجة لوجين، تتسجل كـ«محتاجة تسجيل دخول» وتتساب.
- التثبيت بيحمّل Node.js/CloakBrowser/ffmpeg على الجهاز المحلي — مش على سيرفر مدفوع.
- مش بديل عن الـAPI الرسمي للبلاتفورمات، وبيتقفل لو الموقع غيّر حاجة (`UPSTREAM_BROKEN`).

## المخرجات
JSON منظم جاهز يتحط في تقرير أو يتحوّل لجدول — مناسب لأبحاث المنافسين والسوق.
