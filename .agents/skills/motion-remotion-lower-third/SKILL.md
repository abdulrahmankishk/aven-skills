---
name: motion-remotion-lower-third
description: 'لوور ثيرد بالكود (Remotion) — لما تحتاج اسم'
---

# لوور ثيرد بالكود (Remotion)

**الحالة:** ⚙️ متثبتة في بيئة الإنتاج (مش هنا) · **المسار:** `motion/01-remotion-lower-third` · **بيتطلب:** Node 22 · Remotion 4.0.549

## إمتى تستخدمها
لما تحتاج اسم المنطقة/السعر يظهر بأنيميشن فوق الفيديو بدل ما تحرقه بالكلام.

## الخطوات
1. اعمل مشروع Remotion: `npx create-video@latest`.
2. حط الفيديو في `public/` واستدعيه بـ`<OffthreadVideo>`.
3. استخدم `interpolate` + `spring` للحركة، ومدة ٢٠ فريم للدخول.
4. الرندر: `npx remotion render LowerThird out.mp4`.

## أمر جاهز
```bash
npx create-video@latest lower-third --template=blank
npx remotion render LowerThird out/lower.mp4 --props='{"title":"النرجس","price":"8,500,000"}'
```

## الحدود
الرندر على الـCPU عندنا: ٩٠ فريم 1080×1920 في ~٣٠ ثانية. الفيديوهات الطويلة بطيئة. الخط العربي محتاج تحميل Cairo في الـCSS.

## المخرجات
MP4 موشن جرافيك.
