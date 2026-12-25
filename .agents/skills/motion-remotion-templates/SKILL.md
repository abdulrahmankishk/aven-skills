---
name: motion-remotion-templates
description: '٥٠ قالب Remotion مجاني (MIT) — مكسب سريع'
---

# ٥٠ قالب Remotion مجاني (MIT) — مكسب سريع

**الحالة:** ⚙️ محتاجة إعداد (npm install) · **المصدر:** https://github.com/RenderComp/free-remotion-templates (MIT) · **نسخة محلية:** `vendor/remotion-templates/`

## إيه هو
٥٠ قالب موشن جاهز، كل واحد كومبوننت React بيرندر MP4 على Remotion (المثبت عندنا ✅). الكومبوننتس في `src/components/<composition-id>/`، مفيش خطوط ولا صور ولا صوت مرفق، والمكتبات المطلوبة `remotion` و`react` بس.

## التشغيل
```bash
cd vendor/remotion-templates && npm install
npm run dev                      # استوديو على 3000
npm run render -- kpi-counter    # يكتب out/kpi-counter.mp4
```
أول رندر بينزّل متصفح headless مرة واحدة وبياخد دقايق؛ اللي بعده أسرع.

## القيمة لكشك
- **kpi-counter** — عدّاد أرقام لإحصائيات المنطقة وسعر المتر.
- bar-chart-anim / line-chart-anim — رسوم للمقارنات السعرية.
- chapter-title / kinetic-word-stack / bounce-in-headline — عناوين للريلز.
- **مفيش خطوط عربية مرفقة:** أي قالب فيه نص عربي محتاج Noto Sans Arabic من `lib/aven.py` + اتجاه RTL، وألوان Aven: `#0E5C3E` / `#C6A15B` / `#F6F3EC`.

## حدود
- **لسه مترندرش ولا قالب اشتغل** — الحالة ⚙️ لحد أول رندر ناجح.
- npm install تقيل (Remotion + React) على جهاز ١.٩ جيجا رام.
