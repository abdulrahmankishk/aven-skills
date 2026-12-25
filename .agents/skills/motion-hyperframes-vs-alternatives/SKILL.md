---
name: motion-hyperframes-vs-alternatives
description: 'HyperFrames والبدائل — مقارنة عملية — | | HyperFrames'
---

# HyperFrames والبدائل — مقارنة عملية

**الحالة:** 📄 مرجع · آخر تحقق: ١٣ ديسمبر ٢٠٢٦ (من صفحة المستودع والـREADME الرسمي)

## HyperFrames دي إيه بالظبط
- **المستودع:** `heygen-com/hyperframes` · **الرخصة:** Apache 2.0 · ★97.5k · اتعمل مارس ٢٠٢٦.
- **الوصف الرسمي:** «free, open-source framework for turning HTML, CSS, JavaScript, media and seekable animations into deterministic MP4 videos» — **بدون React**.
- **وظيفتها في الـpipeline بتاع الدليل:** هي المحرك اللي بياخد صفحة الـHUD/المونش جرافيك (HTML+GSAP) ويطلّعها فيديو حقيقي بدل تسجيل الشاشة.
- **مجانية ولا لأ:** الإطار نفسه **مجاني بالكامل** (Apache 2.0، تشغيل محلي). اللي بفلوس هو HyperFrames Studio Pro (٢٥$ شهريًا) لإضافة موديلات فيديو/صوت جاهزة + كريدتس. الدليل بيقول «مجاني» وهو محق في الإطار.
- **بتشتغل فين:** CLI محلي (`npx skills add heygen-com/hyperframes`)، أو app على الماك/ويندوز/لينكس، أو في المتصفح، أو من وكيل (Claude Code/Codex/Cursor).
- **تقنيًا:** Puppeteer + Chrome + ffmpeg (نفس اللي عندنا).

## المقارنة

| | HyperFrames | Remotion | **عندنا: Chrome headless + ffmpeg** | Motion Canvas |
|---|---|---|---|---|
| بيعمل إيه | HTML/CSS/JS → MP4 | React/TSX → MP4 | HTML/CSS/JS → MP4 | موشن جرافيك في المتصفح |
| مجاني | ✅ Apache 2.0 | ✅ (شركات ≤٣ أفراد) | ✅ | ✅ |
| CPU بدون GPU | ✅ | ✅ | ✅ | ✅ |
| مثبت عندنا | ❌ (محتاج `npx` + حزمة) | ✅ في بيئة الإنتاج (٩٠ فريم/٣٠ث) | ✅ **مختبر** | ⚠️ v3.17.2 مفيهاش رندر headless |
| محتاج React | ❌ | ✅ | ❌ | ❌ |
| التعلّم | متوسط | متوسط (لو تعرف React) | **منخفض** (HTML عادي) | متوسط |
| الأنسب لـ | مشاريع كبيرة + سكات جاهزة | موشن جرافيك بالكود بمكوّنات | **مشاهد قصيرة دقيقة عندنا** | محرر تفاعلي |

## الخلاصة العملية
1. **وظيفة HyperFrames مغطاة عندنا بالفعل** — عملت `motion/06-html-to-video/render.py` (٨٠ سطر) واختبرته: لوحة HUD عربية بعدّاد سعر ٨٬٥٠٠٬٠٠٠ وحلقة بتلف، ٢٤ فريم في ٥٠ ثانية. نفس الفكرة: HTML → فريمات → ffmpeg.
2. **Remotion** موجود ومختبر في بيئة الإنتاج (٩٠ فريم 1080×1920 في ٣٠ ثانية) — أسرع من مسار Chrome عندنا، فلو المشهد معقّد استخدمه.
3. **HyperFrames نفسها تستاهل التثبيت لاحقًا** لو حب يشتغل بمكتبة سكات جاهزة (Catalog) — مجانية، بس محتاجة مساحة ووقت تثبيت (Puppeteer/Chromium) ومساحة قرص أكبر مما عندنا هنا. مش بديل ضروري دلوقتي لأن الوظيفة موجودة.
4. **مش محتاجين** أي حاجة مدفوعة: Studio Pro بيدّي موديلات فيديو جاهزة بس — إحنا بنعمل الجرافيك بكودنا.

## مصادر
- https://github.com/heygen-com/hyperframes
- https://raw.githubusercontent.com/heygen-com/hyperframes/main/README.md
