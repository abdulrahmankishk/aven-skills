---
name: github-skill-bundles
description: اصطياد باكدجات مهارات على GitHub وتسطيبها…
---

# اصطياد باكدجات مهارات على GitHub وتسطيبها كلها مرة واحدة

**الحالة:** ✅ (إجراء — شغّال ومتحقق على باكدج حقيقي)

## الفكرة
فيه ريبوهات على GitHub مش مهارة واحدة — **باكدج** فيه ١٠–٤٠ مهارة مترابطة + `plugin.json`. بدل ما تنسخهم واحدة واحدة، بتضيف الـmarketplace مرة واحدة وبتسطّبهم كلهم بأمر واحد.

## إزاي تعرف إن الريبو باكدج (قبل ما تفتحه)
1. جوه الريبو فيه مجلد **`.claude-plugin/`** فيه `plugin.json` و`marketplace.json`.
2. فيه مجلدات مهارات كل واحدة فيها `SKILL.md` (ممكن تكون في الجذر أو في `skills/`).
3. `plugin.json` فيه `"skills": "./"` أو مسار، و`license`.
4. النجوم + آخر commit — باكدج نشط = تحديثات آخر أسبوعين.

## التسطيب (أمرين)
```
/plugin marketplace add <owner>/<repo>
/plugin install <plugin-name>@<marketplace-name>
```
> اسم الـmarketplace هو `name` جوه `marketplace.json` — مش دايمًا نفس اسم الريبو.

## مثال متحقق (اتعمل فعليًا)
باكدج **day-trader-skill**: ١١ مهارة تداول، MIT، ★13,343.
```
/plugin marketplace add Jakeschincariol/day-trader-skill
/plugin install day-trader-skill@day-trader-skill
```
المهارات بتظهر باسم namespace: `day-trader-skill:trader-scanner` وهكذا.

## قبل أي تسطيب — فحص إلزامي
1. **الرخصة**: MIT/Apache → تمام. بدون رخصة → متسطّبش.
2. **النجوم والحداثة**: فوق ٥٠ ألف وله علاقة بشغلنا → المكتبة + الريبوهين. تحت كده → يتسجل مرجع.
3. **مفاتيح API**: لو محتاج مفتاح مدفوع → «مدفوع — متستخدمش».
4. **سكربتات**: لو فيه `.sh`/`.py` بيتنفّذ تلقائي — اقراه الأول.
5. **SkillSpector** قبل التثبيت (قاعدة المالك).

## الفايدة العملية عندنا
أي باكدج نلاقيه بيخص شغلنا (مونتاج، عقارات، سيلز، ماركتنج) → بناخد منه المهارات كلها **مرة واحدة** بدل مهارة مهارة، وبنحطها في المكتبة بنفس الترقيم.

## المصدر
ريل @elbedwehy.tech (24 ديسمبر 2026) — https://www.instagram.com/reel/DhWLyg4AYcv/
+ تجربة فعلية على `Jakeschincariol/day-trader-skill`.
