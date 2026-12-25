---
name: montage-realestate-video-montage
description: 'Real estate Reel & B-roll edit'
---

# Real Estate Video Montage & Talking-Head + B-Roll

Use this skill when planning, scripting, editing, or reviewing real estate videos (especially vertical 9:16 Reels for Fifth Settlement / New Cairo listings, market updates, and broker positioning).

## 1. Structure of a High-Converting Property Reel (30–60s)
1. **0:00–0:03 — Visual + Verbal Hook**
   - Show the strongest visual frame FIRST (view, double-height living room, facade at golden hour, or price reveal).
   - Never start with «أهلاً بيكم في حلقة جديدة...». Start with tension or specificity:
     - *Price/Value:* «شقة ٢٠٠ متر في التجمع الخامس بسعر متر أقل من السوق بـ ١٥٪...»
     - *Mistake:* «لو بتشتري في التجمع دلوقتي، في غلطة واحدة بتضيع مليون جنيه.»
     - *Tour:* «تعالى أوريك فيلا جاهزة للاستلام في ٥٠ ثانية.»
2. **0:03–0:10 — Talking-Head Context + Proof**
   - Broker on camera (medium close-up, eyes at top-third line).
   - Quick lower-third / price / area overlay card.
3. **0:10–0:40 — Talking-Head + B-Roll Rhythm**
   - Cut every **2–4 seconds** during B-roll tours.
   - Use **J-cuts / L-cuts**: let the voice continue over room transitions so the viewer feels flow.
   - Camera move rule: match each room to a steady move (push-in for focal wall, slow pan for wide living area, tilt-up for ceiling height).
   - Cut dead air (`>= 400ms` silence) and filler words («يعني»، «آآآ»، repeated takes).
4. **0:40–0:55 — Qualification & Reality Check**
   - Be honest about pros **and** one real trade-off (builds huge trust).
   - Mention exact delivery status, finishing type, and down payment/installments.
5. **0:55–0:60 — Clear Single CTA**
   - One action only: «ابعتلي كلمة "معاينة" على واتساب/DM وهبعتلك السعر واللوكيشن وموعد المعاينة.»

## 2. Audio & Subtitles Rules
- Normalize voice to **-14 LUFS** (true peak `-1.0 dBTP`).
- Background music: instrumental, `-20` to `-26 dB` under speech, fade out cleanly.
- Captions: **high-contrast, 2–5 words per beat**, inside the **Instagram/TikTok safe zone** (keep clear of bottom 20% and right 15% UI buttons).
- For **Arabic RTL** burned captions: verify shaping (use HarfBuzz/Pillow with `libraqm`, or ASS/libass via FFmpeg compiled with `libass`/`harfbuzz`) so letters never render disconnected or reversed!

## 3. Editing Workflow (Agent Execution)
1. Inventory raw clips with `ffprobe` (duration, resolution, rotation, fps, audio).
2. Propose an edit plan in plain language (cut list, B-roll placement, caption style, target duration).
3. Wait for confirmation before heavy renders.
4. Render preview (`720p` fast), inspect frames/pacing, then export final (`1080x1920`, H.264, `yuv420p`, `30fps`, `CRF 18–22`).
5. Also generate a **WhatsApp-ready copy** (`< 16 MB`).
