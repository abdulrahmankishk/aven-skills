---
name: real-estate-montage-styles
description: Instagram & GitHub real estate Reel editing...
---

# Real Estate Montage & Motion Graphics Styles (Instagram + GitHub 2026)

Complete reference playbook of proven Instagram & GitHub editing styles for real estate Reels, TikToks, Shorts, and walkthroughs (Fifth Settlement / New Cairo & global luxury).

## 1) Top 7 Instagram Real Estate Reel Styles

### 1. Speed Ramp + Fast Zoom Tour (High Energy — 15–30s)
- **Best for:** Modern apartments, villas, furnished units, first impressions.
- **Pacing:** Slow (0.5x) on hero focal details → fast ramp (4x–8x) through doorways/hallways → snap back to 0.5x/1x on next room reveal.
- **Transitions:** Whip pan / zoom-in blur matched to camera direction + subtle whoosh SFX.
- **Sound:** Beat-synced instrumental track (cut on downbeats).
- **Hook:** Open with the best room or facade already moving in `0:00–0:02`.

### 2. Before & After Transformation (Highest Instagram Send Rate — 20s)
- **Why it works:** Sends/shares are Instagram's #1 ranking signal. Couples/families share transformations immediately.
- **Structure:**
  - `0:00–0:02`: "Before" shot (empty / core & shell / old finish) held long enough to register.
  - `0:02–0:03`: Hard cut or swipe/wipe on the beat to "After".
  - `0:03–0:15`: 3–4 crisp "After" angles (2–3s each).
  - `0:15–0:20`: Cost, duration, or price difference + single CTA.

### 3. Talking-Head + B-Roll Advisor Cut (Highest Trust & Leads — 35–55s)
- **Best for:** Explaining real price/sqm, resale mistakes, honest pros & cons.
- **Pacing:** Cut all silence `>= 400ms` (`dead-air-cleanup`), punch zoom 1.08x on emphasis lines, insert B-roll every `2.5–4s` with **J-cuts/L-cuts**.
- **Motion Graphics:** Minimal lower-third (name/area) + animated price/area stat card (`remotion-property-video`).
- **Rule:** Mention **one real trade-off** early — instantly beats glossy sales ads.

### 4. Luxury Editorial / Calm Cinematic (High-Ticket Villas — 30–45s)
- **Pacing:** Longer holds (`3–5s`), slow gimbal push-ins, natural light/golden-hour color grade, zero flashy transitions.
- **Typography:** Thin, refined title card at `0:01` (compound + area + price only), generous negative space.
- **Audio:** Clean ambient sound (door latch, breeze, footsteps) + soft low piano/cello bed ducked under voice.

### 5. Neighborhood Authority Reel (Evergreen — 30s)
- **Best for:** Building Fifth Settlement authority without needing a single unit.
- **Structure:**
  - `0:00–0:02`: Specific local claim («٣ أسباب تخلي المربع الذهبي...»).
  - `0:02–0:24`: 3–4 spots/landmarks (`5s` each) with on-screen label + map pin overlay.
  - `0:24–0:30`: Link back to real prices/budget + CTA («اكتبلي "خريطة"»).

### 6. Kinetic Typography / Text-Led Price Breakdown (No Face Needed — 15–30s)
- **Best for:** Quick market updates, installment plans, photo-only listings.
- **Visuals:** Animated property photos (`Ken Burns` gentle zoom) + bold RTL Arabic word-by-word captions on dark scrim.
- **Rule:** Max 2–5 words per beat; high contrast inside safe zones (top `180px`, bottom `320px`, right `140px`).

### 7. Split-Screen Comparison («أ ولا ب؟» — 20–35s)
- **Best for:** Comparing two compounds, two finishes, or advertised price vs. real price/sqm.
- **Visuals:** Top/bottom 9:16 split with clean divider, checkmarks/numbers ticking in sync with voiceover.

## 2) 2026 Instagram Algorithm & Publishing Rules
- **Top ranking signals:** Watch time / completion rate, likes/reach, and **Sends/reach (strongest)**.
- **Sweet spot duration:** `15–45 seconds` (a 20s Reel finished beats a 60s Reel skipped).
- **Caption rule:** First `125 chars` = the hook + price/area (Instagram truncates after that).
- **Hashtags:** `3–5` targeted tags only (1 broad + 2 local Fifth Settlement/New Cairo + 1 format tag).
- **Audio compliance:** Trending IG audio is for organic only — if boosting/ads, use royalty-free / Meta Sound Collection from the start!

## 3) FFmpeg Quick Recipes for Key Styles
- **Speed Ramp / Fast-Forward Middle Clip (4x):**
  `ffmpeg -i in.mp4 -filter:v "setpts=0.25*PTS" -an fast.mp4`
- **Ken Burns Slow Zoom on Listing Photo (4s, 1080x1920):**
  `ffmpeg -loop 1 -i room.jpg -vf "scale=2160:-1,zoompan=z='min(zoom+0.0012,1.18)':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d=120:s=1080x1920:fps=30" -t 4 -c:v libx264 -pix_fmt yuv420p kenburns.mp4`
- **Vertical Split-Screen (Top vs Bottom):**
  `ffmpeg -i top.mp4 -i bot.mp4 -filter_complex "[0:v]scale=1080:960:force_original_aspect_ratio=increase,crop=1080:960[t];[1:v]scale=1080:960:force_original_aspect_ratio=increase,crop=1080:960[b];[t][b]vstack=inputs=2" -c:v libx264 -pix_fmt yuv420p split.mp4`
- **Arabic RTL Captions:** Always render transparent PNG frames via `Pillow` (`libraqm=True`) + `Noto Sans Arabic` and composite with `overlay=0:0`.

## 4) GitHub Open-Source Companion Patterns
- `kajisho5/ffmpeg-skill` & `kajisho5/motion-graphics-skill` — deterministic FFmpeg cuts + overlay layers.
- `browser-use/video-use` — audio-first conversational edit plan + confirm before render.
- `vidmoat/skills` (`real-estate-editor`, `walkthrough-tour`, `speed-ramps`, `dead-air-cleanup`, `audio-ducking`, `colour-grade`, `captions`).
- `haidrrrry/claude-remotion-skill` — Remotion kinetic typography & data cards.

<!-- الوصف الكامل (الأصلي) -->
Instagram & GitHub real estate Reel editing styles
