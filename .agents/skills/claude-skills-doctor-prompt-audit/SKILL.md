---
name: doctor-prompt-audit
description: /doctor prompt-audit — مراجعة تعليماتك…
---

# /doctor prompt-audit — مراجعة تعليماتك القديمة في Claude Code

**الحالة:** ✅ (أمر رسمي جوه Claude Code — مش محتاج أي إعداد)

## إيه المشكلة اللي بيحلها
Anthropic قالت إنها شالت **أكتر من 80%** من الـsystem prompt بتاع Claude Code لموديلات Opus 5 و Fable 5، ومن غير أي فرق ملموس في نتايج الكودينج (24 يوليو 2026).
النتيجة: ملفات التعليمات القديمة (CLAUDE.md / AGENTS.md / skills) اللي اتكتبت للموديلات القديمة بقت مليانة تعليمات زيادة أو متناقضة، وهي اللي بتخلي الموديل الجديد يشتغل أضعف.

## الأمر
داخل Claude Code اكتب:
```
/doctor prompt-audit
```
بيقرا ملفات التعليمات في المشروع ويطلع:
- كل تعليمة **قديمة** مش ليها لازمة مع الموديل الحالي.
- كل تعليمتين **بيناقضوا** بعض.
- اقتراح التعديل لكل واحدة.

**ما بيغيّرش أي حاجة قبل ما توافق** — القرار الأخير لك.

## المصادر (متحققة)
- التوثيق الرسمي للأوامر: https://code.claude.com/docs/en/commands
- ملف الأمر نفسه: https://github.com/anthropics/skills/blob/main/skills/claude-api/shared/prompt-audit.md
- تشانج لوج Claude Code 2.1.283 (إضافة `/doctor prompt-audit`).
- مقال Anthropic عن تقليل الـprompt 80%: https://claude.dev/blog/the-new-rules-of-context-engineering-for-claude-5-generation-models/

## إمتى تستخدمه
- لما الـAgent يبدأ يتجاهل تعليمات مكتوبة في CLAUDE.md.
- بعد أي ترقية موديل.
- قبل تسليم مشروع لحد تاني.

## الحدود
- بيشتغل على ملفات المشروع الحالي بس.
- الاقتراحات مش بتتطبق لوحدها — لازم توافق.
- مش هيقلل عدد التوكنز في المحادثة نفسها؛ هو بينضّف التعليمات بس.
