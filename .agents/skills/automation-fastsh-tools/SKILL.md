---
name: automation-fastsh-tools
description: '٣ أدوات من fastsh — منفّذة عندنا وشغّالة (مش أفكار)'
---

# ٣ أدوات من fastsh — منفّذة عندنا وشغّالة (مش أفكار)

**الحالة:** ✅ متثبتة ومختبرة · **الأصل:** https://github.com/QwinkleTee/fastsh (MIT) — البرنامج نفسه ويندوز، لكن التلات أفكار دي اتنفذت عندنا على لينكس

## ١) smart_digest — اسحب الجزء المطلوب بدل الصفحة كلها
```bash
python3 lib/smart_digest.py --url URL                        # خريطة الصفحة: كل العناوين
python3 lib/smart_digest.py --url URL --heading "التكلفة"     # قسم واحد بالعنوان
python3 lib/smart_digest.py --url URL --selector "#pricing"   # عنصر بالمعرّف/الكلاس
```
**قياس حقيقي (١٣ ديسمبر):**
- موقع عقاري — `tatweermisr.com`: الصفحة الخام **٢٢٥,٢٠٠ بايت**، النص الكامل **٣,٨٥٨ حرف**، والخريطة طلّعت **٣٣ عنوان** من غير سحب أي محتوى زايد.
- صفحة gwk (ستاتيك): النص الكامل ٨,٩٩٨ حرف → قسم «بيشتغل إزاي» **٤١٨ حرف** = **وفّرت ٩٥٪**.

**حدود حقيقية:** المواقع اللي بتبني بالـJS (زي مواقع المطوّرين) النص فيها مش في الـHTML، فالسكشن بيرجع فاضي — هناك استخدم المتصفح السحابي. البرنامج بيعتذر بوضوح لو الصفحة رفضت (429/403) ومش بيحاول يلف على الحماية.

## ٢) outline — خريطة أي ملف كود
```bash
python3 lib/outline.py marketing/01-carousel-instagram/carousel.py
python3 lib/outline.py FILE --match render
```
**نتيجة حقيقية على سكربت عندنا:** `carousel.py` (٩٠ سطر) → ٤ عناصر: `cover_slide(photo,title,price,area)` سطر ١٦ · `bullet_slide(i,total,bullets,title)` ٣٠ · `cta_slide(phone,note)` ٤٨ · `main()` ٦٠.
يدعم Python (بـast، دقيق) وJS/TS وRust وGo وShell (regex).

## ٣) run_batch — أوامر مستقلة في نداء واحد
```bash
python3 lib/run_batch.py --json '["df -h /tmp","python3 --version","ls /downloads | wc -l"]'
python3 lib/run_batch.py --file cmds.json --timeout 30 --max-out 400
```
**نتيجة حقيقية:** ٣ أوامر خلصت في **٠.٠٣ ثانية** بمخرج مختصر لكل واحد (exit code + زمن + أول ٤٠٠ حرف).
القاعدة: كل أمر **مستقل** — مفيش اعتماد بينهم. لو فيه اعتماد، استخدم bash عادي.

## ليه دي مهمة
الثلاثة بيقللوا استهلاك السياق (المشكلة الحقيقية عند الشغل على صفحات كبيرة) وبيسرّعوا المراجعة. ودي نفس الأفكار اللي fastsh بيعملها على ويندوز — عندنا على لينكس، بأدوات بايثون بسيطة ومن غير أي اعتماد خارجي.
