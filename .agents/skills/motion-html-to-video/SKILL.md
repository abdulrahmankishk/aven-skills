---
name: motion-html-to-video
description: 'HTML/CSS → فيديو (Chrome headless) — لما تحتاج موشن'
---

# HTML/CSS → فيديو (Chrome headless)

**الحالة:** ✅ متثبتة ومختبرة · **المسار:** `motion/06-html-to-video` · **بيتطلب:** google-chrome 159 + ffmpeg

## إمتى تستخدمها
لما تحتاج موشن جرافيك دقيق (لوحات HUD، عدّادات، خطوط بتترسم، تايبوغرافي متحرك) — بتكتبه HTML/CSS/JS وتطلّعه فيديو.
دي نفس الفكرة اللي HyperFrames مبني عليها، بس بـ٨٠ سطر عندنا.

## الخطوات
1. اكتب صفحة HTML بمقاس الفيديو (1920×1080) بتقرا `?t=` (الثانية) وترسم الحالة عند اللحظة دي — **كل الحركة دالة في t، مش CSS animation** (كده كل فريم مضمون).
2. حمّل خط Cairo بـ`@font-face` من `file:///downloads/skills-library/assets/Cairo.ttf`.
3. راجع فريم واحد الأول: `--t 2.4`.
4. لو تمام، اطلع الفيديو.

## أمر جاهز
```bash
python3 motion/06-html-to-video/render.py --html motion/06-html-to-video/hud_demo.html \
  --out output/hud.mp4 --dur 1.6 --fps 15
python3 motion/06-html-to-video/render.py --html motion/06-html-to-video/hud_demo.html \
  --out output/frame.png --t 2.4
```

## الحدود
**السرعة:** ~٢ ثانية لكل فريم 1080p على النواة الواحدة → ثانية فيديو بـ25fps ≈ ٥٠ ثانية رندر. مناسب للمشاهد القصيرة (٢-٥ ثواني)، مش لفيديو ٣٠ ثانية كامل — قطّع المشاهد واعمل كل واحد لوحده.
محتاج Chrome (موجود: 159) وNode مش مطلوب. الـGPU مش مستخدم (software rendering).

## المخرجات
MP4 أو PNG فريم واحد للمراجعة. مثال جاهز: `output/demo-html-frame.png` و`output/demo-html-hud.mp4`.
