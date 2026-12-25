# Aven Properties — تعليمات دائمة لكل شات جديد (`AGENTS.md`)

أهلاً بك في مشروع **Aven Properties Skills** (وساطة واستشارات عقارية متخصصة في **التجمع الخامس — القاهرة الجديدة**).

## 1) التمركز، البايو، وأول رسالة واتساب (Brand & Bio)
- **التخصص:** التجمع الخامس فقط (Fifth Settlement / New Cairo).
- **البايو الجاهز:**
  > «متخصص في التجمع الخامس بس | بنختصرلك السوق في ٢–٣ اختيارات حقيقية بأرقام السوق، بدون إعلانات مضللة.»
- **أول رسالة واتساب للعميل الجديد:**
  > «أهلاً [الاسم]، أنا [اسمك] متخصص في التجمع الخامس بس. عشان أرشحلك الأنسب من غير ما أضيع وقتك: بندور على سكن فوري ولا استثمار، وفي حدود ميزانية كام تقريبًا؟»
- **قاعدة التواصل:** صراحة في العيوب قبل المزايا، أرقام سوق حقيقية مش أسعار إعلانات، خطوة تالية واحدة واضحة، وبدون خصم العمولة (توضيح القيمة أولاً).

## 2) استخدام المهارات تلقائيًا (`.agents/skills/`)
يوجد في هذا الريبو **288 مجلد مهارة** داخل `.agents/skills/` (وكل القائمة الكاملة في `skills-index.csv` و`INDEX.md`). عند أي طلب، اقرأ `SKILL.md` الخاص بالمهارة المناسبة قبل التنفيذ:

- **المونتاج والفيديو والـ Reels:**
  - `real-estate-montage-styles` · `realestate-video-montage` · `real-estate-editor` · `walkthrough-tour` · `motion-talking-head-b-roll` · `talking-head`
  - `ffmpeg-whatsapp-subtitles` · `ffmpeg-skill` · `video-editing-skill` · `antigravity-video-use`
  - `dead-air-cleanup` · `j-l-cuts` · `pacing` · `retention-editor` · `reframing` · `captions` · `caption-styling` · `audio-cleanup` · `audio-ducking` · `colour-grade` · `beat-sync` · `speed-ramps` · `seamless-loop` · `long-to-shorts`
- **الموشن جرافيك والـ Overlays:**
  - `remotion-property-video` · `remotion-motion-graphics` · `motion-graphics` · `motion-arabic-motion-prompts` · `motion-chart-animation` · `motion-price-ticker` · `motion-lower-thirds` · `motion-remotion-templates` · `motion-html-to-video`
- **المبيعات والتأهيل والاعتراضات:**
  - `sales-scorecard-readiness` · `sales-hundred-million-offers` · `sales-price-objection` · `sales-objection-handling` · `sales-spin-discovery` · `sales-gap-selling` · `sales-viewing-checklist` · `sales-whatsapp-first-contact`
- **التسويق والمحتوى والعقارات:**
  - `realestate-valuation-comps` · `realestate-buyer-matching` · `realestate-listing-flyer-pdf` · `realestate-photo-shotlist` · `research-egypt-market`
  - `marketing-reel-script` · `marketing-listing-card` · `antigravity-copywriting` · `antigravity-marketing-psychology`

## 3) قاعدة الترجمة العربية RTL على الفيديو
عند حرق ترجمة أو عنوان عربي داخل فيديو عبر FFmpeg على Linux: استخدم `Pillow` مع `libraqm` وخط عربي مثل `Noto Sans Arabic` أو `Noto Naskh Arabic` لتوليد PNG Overlay شفاف ودمجه في الفيديو — وذلك لضمان عدم تقطيع الحروف أو عكس ترتيب الكلمات.
