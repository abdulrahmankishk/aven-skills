---
name: anidoodle-art-code
description: رسم وموشن بالكود — ٣٢ ستايل
---

# anidoodle — رسم وأنيميشن مكتوب بالكود

**الحالة:** ⚙️ محتاجة تسطيب (Node + Chromium — متجربتش عندنا) · **المصدر:** https://github.com/alexgreensh/anidoodle · **الرخصة:** Apache-2.0 · **مجاني بالكامل** (مفيش API key) · ★3,455 · آخر دفعة 2026-12-07

## إيه هي
مكتبة بترسم **بالكود**: رسومات · لوحات · خط زمني للرسم (timelapse) · لوبات · أفلام شرح · أفلام إطلاق · ويب آرت تفاعلي — في **٣٢ ستايل** (رصاص وألوان مائية · ماركر كوميك · رايزوغراف · بكسل آرت · حفر خشب · سومي-إي · تطريز · زيتي · ستايل حكاية شعبية...).
كل خط في الرسمة دالة، وكل نغمة مكتوبة — فالنتيجة **نفسها بالظبط على أي جهاز وفي أي مقاس** (deterministic).

## إمتى تستخدمها
- **فيللم إطلاق مشروع**: قالب جاهز (`launch.mjs`) بيقطع فيلم على النغمة: شات بيكتب نفسه، إجابات بتتفتح، حروف ملء الشاشة، كارت نهاية.
- **شرح بالرسم**: مخطط/خريطة مبسطة لمنطقة أو مقارنة بين عقارين — مرسومة مش مولّدة بـAI.
- **لوبات وكوفرات** للريلز والستوري (GIF / MP4 بصوت / WebM بخلفية شفافة).
- **رسومات ثابتة للطباعة** (still بجودة مضاعفة) للكروت والبروشور.

## التسطيب
```bash
# في Claude Code
/plugin marketplace add alexgreensh/anidoodle
/plugin install anidoodle@alexgreensh-anidoodle
```
أو أي وكيل بيقرا سكيلز: انسخ `skills/anidoodle/SKILL.md`.

## التشغيل اليدوي (المحرك)
```bash
node <anidoodle>/engine/tools/scaffold.mjs ~/art --still hero --film intro --format 9x16 --duration 60
cd ~/art && npm install && npx playwright-core install chromium

node tools/still.mjs  hero  --out out/hero.png --scale 2     # رسمة ثابتة بجودة طباعة
node tools/render.mjs intro --out out/intro.gif              # لوب · .mp4 بالصوت · .webm بخلفية شفافة
node tools/emit.mjs   intro --out out/intro.html             # القطعة كلها في ملف واحد أوفلاين
node tools/gate.mjs   hero                                   # فحص الثبات والعقد والفراغات الصوتية
node tools/verify-export.mjs intro --file out/intro.mp4      # يتأكد من الملف اللي هتسلّمه
node tools/music.mjs check score.ts#myScore                  # فحص النغمة: مقام · loudness · توازن
```

## الحدود
- **محتاجة Node + Chromium (playwright-core)** — يعني مش هتشتغل في بيئة من غير متصفح.
- **باكدج الأصوات الاختياري ٣٧٣ ميجا** (٨ آلات حقيقية مسجّلة) — من غيره كل النغمات بتشتغل بس بالسينث.
- الستايلات مرسومة بإيد فنان — النتيجة **مش صورة واقعية**؛ متستخدمهاش كصورة عقار. صور العقارات لازم تكون صور حقيقية (قاعدة المالك: ممنوع صور AI للعقار).
- التسطيب عندنا **لسه متجربش** — محتاج مساحة وتحميل Chromium.

## لصالح Aven
أحسن استخدام: **فيلم إطلاق لمشروع** أو **كارت مقارنة مرسوم** بين منطقتين، ولوبات للريلز. مش للصور العقارية نفسها.
