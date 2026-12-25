---
name: motion-arabic-motion-prompts
description: 'برومبتات موشن معرّبة (من Claude Motion Pack) — كل مرة'
---

# برومبتات موشن معرّبة (من Claude Motion Pack)

**الحالة:** ✅ متثبتة ومختبرة · **المسار:** `motion/08-arabic-motion-prompts` · **بيتطلب:** مفيش للتوليد · Remotion لو هتنفّذ

## إمتى تستخدمها
كل مرة محتاج حركة في ريل أو ستوري أو مقدمة فيديو: عنوان حركي، كابشن كلمة بكلمة، شريط بياني للأسعار، عدّاد، زوم على تفصيلة، لوجو ستينج.

## الخطوات
1. `python3 prompts.py --list` تشوف الـ٨ حركات.
2. تختار الحركة وتدي القيم (`--text`, `--data`, `--number`...) فيطلع برومبت جاهز بهوية Aven (أخضر `#0E5C3E`، ذهبي `#C6A15B`، رمل `#F6F3EC`، خط Cairo).
3. تلصقه في Claude Code مع Remotion، أو تنفّذ النسخة المحلية: `video/06-subtitles` للكابشن، `motion/02-price-ticker` للعداد، `video/02-ken-burns` للحركة الهادية.
4. تتأكد إن الفريم الأول كامل قبل التصدير.

## الأمر الجاهز
```bash
cd /downloads/skills-library/motion/08-arabic-motion-prompts
python3 prompts.py --move chart --data output/prices.csv --title "أسعار النرجس"
python3 prompts.py --move title --text "التجمع الخامس بس. وبأرقام."
```

## الحدود
- البرومبتات دي مكتوبة لـClaude Code مع Remotion/HyperFrames. من غير Claude، نفّذها بـffmpeg (الكابشن والزوم) أو Remotion المحلي في `/downloads/tools/reel-studio`.
- مفيش توليد فيديو بالـAI (مدفوع). الحركة كلها كود.
- المصدر الأصلي: `vendor/sanskaar/Claude-Motion-Pack.pdf` + `Claude-Motion-Graphics-Prompts.pdf` (مجاني، مفيش رخصة مكتوبة).
