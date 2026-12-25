---
name: marketing-carousel-system
description: 'سيستم كاروسيل Aven (براند نوت + ديزاين سيستم + تخطيط)'
---

# سيستم كاروسيل Aven (براند نوت + ديزاين سيستم + تخطيط)

**الحالة:** ✅ متثبتة ومختبرة · **المسار:** `marketing/13-carousel-system` · **بيتطلب:** Pillow + خط Cairo (متثبتين)

## إمتى تستخدمها
قبل أي كاروسيل. بدل ما تبدأ من الصفر كل مرة: البراند نوت والديزاين سيستم ثابتين، والسكربت بيطلع خطة السلايدات ويرسمها.

## الخطوات
1. اقرأ `brand-note-aven.md` و`design-system-aven.md` (ثابتين، بيتغيروا بس لما الهوية تتغير).
2. `python3 plan.py --topic ... --points "نقطة|نقطة|نقطة" --keyword سعر` يطلع خطة السلايدات + `-plan.json`.
3. زوّد `--render` وهو يستدعي `marketing/01-carousel-instagram/carousel.py` ويرسم PNG 1080×1350.
4. بص على أول سلايد بعينك قبل النشر (نص كامل جوه الكادر، صورة العقار فعلًا).

## الأمر الجاهز
```bash
cd /downloads/skills-library/marketing/13-carousel-system
python3 plan.py --topic "أسعار النرجس" --points "سعر المتر 26.5 ألف|٣ مشاريع جديدة|الاستلام 2027" \
  --keyword سعر --render --photo ../../assets/photos/living-ccby.jpg \
  --price 8500000 --phone 01065637798 --out ../../output/carousel-aven
```

## الحدود
- الكاروسيل بيطلع ٣ سلايدات (غلاف + مواصفات + CTA) لما النقط ٤ أو أقل. أكتر من ٤ نقط = سلايد مواصفات تاني.
- الصور: لازم صورة عقار حقيقية. صور Stocksnap CDN محجوبة، استخدم Wikimedia Commons (CC BY) أو صوره هو.
- مفيش رندر فيديو من نفس السكربت. الحركة من `motion/08-arabic-motion-prompts`.
