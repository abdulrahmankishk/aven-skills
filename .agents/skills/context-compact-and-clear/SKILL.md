---
name: compact-and-clear
description: /compact و auto-compact و /clear — إدارة…
---

# /compact و auto-compact و /clear — إدارة الـcontext نفسه

**الحالة:** ✅ شغال ومتحقق من توثيق Anthropic

## الأدوات
| الأمر | بيعمل إيه |
|---|---|
| `/compact` | يلخّص المحادثة ويحرّر مساحة — بتتحكم فيه إنت |
| auto-compact | بيشتغل تلقائيًا لما تقرب من النافذة، بيلخّص أقدم جزء |
| `/clear` | يبدأ سيشن جديد من الصفر (العدّادات بترجع صفر) |
| `/context` | يوريك الـcontext متقسّم على إيه |

## القاعدة العملية
1. **محادثة لكل مهمة** — أنضف وأرخص من محادثة واحدة طويلة.
2. **قبل ما تقفل مهمة طويلة:** خلّي Claude يكتب «وصلنا لفين · فاضل إيه · الخطوة الجاية» — الملخص ده هو اللي تكمّل بيه في محادثة جديدة.
3. `/compact` يدوي أحسن من auto-compact لما تكون عارف إن فيه جزء مش محتاجه.

## المصدر
https://code.claude.com/docs/en/costs (قسم auto-compact window و reduce token usage) · https://code.claude.com/docs/en/model-config (auto-compact window)

## الحدود
- الضغط بيفقد تفاصيل؛ لو التفاصيل مهمة اكتبها في ملف قبل الضغط.
- auto-compact مش «توفير» — ده إنقاذ لما النافذة تتملي.
