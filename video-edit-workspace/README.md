# Edit Videos Workspace (`video-edit-workspace/`)

ارفع أي فيديو خام (أو صور وحدة + فويس أوفر) هنا أو مباشرة في الشات جوه المشروع **`Real Estate Video Edit`**، وقولي الستايل اللي تحبه:

## أوامر سريعة جاهزة
- **«اعملهولي Speed Ramp Reel»** → `real-estate-montage-styles` + `speed-ramps` + `beat-sync` + `reframing`
- **«اعملهولي Talking Head + B-Roll»** → `realestate-video-montage` + `dead-air-cleanup` + `j-l-cuts` + `talking-head`
- **«اعملهولي Before & After»** → `real-estate-montage-styles` + `split-screen` + `pacing`
- **«اعملهولي Luxury Calm Tour»** → `real-estate-editor` + `walkthrough-tour` + `colour-grade` + `audio-ducking`
- **«حولهولي من صور لـ Reel»** → `slideshow-voiceover` + `real-estate-montage-styles` (Ken Burns)
- **«ضيف ترجمة عربي + ضغط واتساب»** → `ffmpeg-whatsapp-subtitles` (`Pillow + libraqm + Noto Sans Arabic` + `<16MB`)

## مخرجات المونتاج القياسية
- **Reel / TikTok / Shorts:** `1080x1920` (9:16), H.264, `yuv420p`, `30fps`, صوت `-14 LUFS`.
- **نسخة واتساب سريعة:** أقل من `16 MB` (`720p`, `+faststart`).
