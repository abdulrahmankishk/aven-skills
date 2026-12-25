---
name: video-reel-studio
description: 'Reel Studio — استوديو ريلز وكيلي (Remotion) — متثبت'
---

# Reel Studio — استوديو ريلز وكيلي (Remotion) — متثبت ومختبر

**الحالة:** ✅ متثبت ومختبر على لينكس (اتصلّح ٣ حاجات) · **المصدر:** github.com/mohamedabdou-ai/reel-studio · **الرخصة:** Apache-2.0 · ★140 · آخر تحديث نوفمبر ٢٠٢٦

## إيه هو
مجموعة مهارات + محرك Remotion بيحوّل تسجيل صوتي (أو فكرة بدون تسجيل) لريل 9:16 بكابشن عربي وموشن جرافيك، بمحرر حي للمراجعة قبل التصدير.
- **المحرك:** Remotion 4.0.521 + React 19 + Tailwind 4 + mediapipe (كشف وش) + whisper.cpp (تفريغ) — 356 حزمة، 617 ميجا.
- **١١ ستايل:** section-deck · kinetic-paper · calligraphic-receipts · paper-collage · liquid-glass · magazine-interview · grid-glide · one-shot · cartoon · documentary · layered-speaker.
- **٥٢ سكربت CLI** في `scripts/` (editor, prepare, render, breakdown, auto-cut, contact-sheet, arabic-check, face-check...).
- **مكتوب لأجل ويندوز + Claude Code**، لكن الـCLI بيشتغل على لينكس بعد التصليحات تحت.
- **مجاني بالكامل** (الكود Apache-2.0). المدفوع الوحيد اختياري: جلسة ١:١ مع صاحبه عبر store.pyraai.cloud.

## التصليحات اللي عملناها عشان يشتغل على لينكس (٣)
1. **الأدوات:** بيتوقع `Tools/bin/ffmpeg.exe` و`node.exe` — عملت نسخ حقيقية (مش symlink، بيرفضها) من ffmpeg/ffprobe/node/git.
2. **الخطوط:** `node scripts/fetch-fonts.mjs` بيرمي استثناء لو Google Fonts مش راجعة subset (vietnamese). عدّلت الشرط في `scripts/fetch-fonts.mjs` من `throw` لـ`warn + continue` → نزّل ٧٤ ملف خط (منهم Cairo عربي) وولّد `engine/public/fonts/manifest.json`.
3. **الميديا:** الأصول لازم تحت `engine/public/Projects/<slug>/media/` مش في جذر المشروع.

## خطوات التشغيل
```bash
cd /downloads/tools/reel-studio/engine && npm install        # 13 ثانية · 617MB
cd .. && node scripts/editor.mjs styles           # الستايلات
node scripts/editor.mjs graphics Projects/<slug>/graphics-spec.json --check
node scripts/editor.mjs graphics Projects/<slug>/graphics-spec.json
node scripts/editor.mjs prepare Projects/<slug>/edit.json
node scripts/editor.mjs render Projects/<slug>/edit.json --frames 75-75 --png --concurrency 1
```

## الاختبار اللي اتعمل
مشهد **evidence-wipe** (قبل/بعد) على صورة عقار حقيقية 1600×1200 بستايل paper-collage، عنوان عربي «نفس الوحدة بعد التحسين»:
- `--check` نجح · `prepare` نجح · `render` فريم واحد = **١٢.٩ ثانية**.
- الناتج: `output/reelstudio-frame.png` (540×960 معاينة) — الكارت الورقي والشريط اللاصق والنص العربي ظهروا صح.

## إمتى نستخدمه
- ريل قبل/بعد لتجديد أو ستاجينج (evidence-wipe) — أسرع من ffmpeg لأنه بيضيف كادر ورقي ونص عربي جاهز.
- مشهد مواصفات/أسعار بدون تسجيل (family: figures / message-board).
- لما نحتاج **محرر حي** يراجعه قبل التصدير.

## الحدود (مهمة)
- **الرام:** ٢ جيجا هنا. الفريم الواحد مشي، لكن رندر ريل كامل (٣٠-٦٠ ثانية × ٣٠ فريم) هيبقى بطيء وممكن يقتل الـOOM. رندر على جهازه أنسب.
- **الكابشن العربي** محتاج whisper.cpp — مش متثبت عندنا (ولا محتاجينه في وضع graphics). لو محتاجه: `engine/tools/install-whisper.mjs` + تقطيع ≤١٥ ثانية.
- المعاينة بتطلع 540×960 (نص المقاس) — الجودة الكاملة بـ`--review`.
- الأسلوب الوكيلي الكامل (١٠ وكلاء: تحليل، تحرير، أصول، صوت، مونتاج، QA، تسليم) مصمم لـClaude Code؛ إحنا بنستخدم الـCLI مباشرة.
- مش بديل لـffmpeg بتاعنا: هو طبقة فوقه لمشاهد الموشن الجاهزة.

## بيستخدمه مين
الريبو نفسه بيقول إنه بيشتغل على ويندوز + Claude Code — اتأكد إنه شغال لينكس عندنا بالاختبار فوق، فالنسخة دي بتصلح للتشغيل من أي وكيل.
