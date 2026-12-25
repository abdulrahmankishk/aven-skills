---
name: context-token-optimizer-fast-path
description: 'Token Optimizer — Fast Path'
---

# Token Optimizer — Fast Path

**الحالة:** ✅ جاهزة للرفع · **المصدر:** KINGSTAR-OMEGA/claude-token-optimizer · **الرخصة:** MIT · **تاريخ:** ٢٥ ديسمبر ٢٠٢٦

## بتعمل إيه
يمنع الاستكشاف العشوائي ويعدّل بالبحث والاستبدال بدل طباعة الملف كله

## ملاحظة الصدق
بيقلل الهدر في شغل الكود. **مفيش اسكيل بيزوّد حجم سياق Claude** — السياق من الموديل والخطة وprompt caching. الاسكيلز بتقلل الهدر أو بتحمّل جزء برّه المحادثة.

## الملفات
`/downloads/context-skills-bundle/token-optimizer-fast-path.zip` — جواه `SKILL.md` في الجذر + ملفات مساعدة + الرخصة.

## الحدود
مفيش مفاتيح ولا حسابات. `context7-docs` بيحتاج `curl` و`jq` وبينده API عام للوثائق.
