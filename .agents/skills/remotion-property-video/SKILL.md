---
name: montage-remotion-property-video
description: 'Property cards & RTL overlays'
---

# Programmatic Property Video & Chart Animation

Use this skill when building animated listing cards, price-per-sqm comparisons, installment timeline graphics, or animated overlays without paying for cloud video editors.

## When to Use
- **Property Spec Card (5–8s intro/outro):** Area, bedrooms, finishing, compound name, delivery date, price.
- **Market Comparison Chart (8–15s):** Bar/line chart comparing Fifth Settlement neighborhoods (e.g., Golden Square vs. Beit El Watan vs. Narges).
- **Installment Breakdown Visual:** Down payment + quarterly installments over 6–8 years.
- **Kinetic Captions / Lower-Thirds:** Branded overlay PNG sequence or Remotion transparent WebM/MOV overlay composited in FFmpeg.

## Workflow Options (Zero Paid APIs)
1. **Lightweight (Python + Pillow + FFmpeg):** Best for simple title cards, counters, and lower-thirds. Fast, tiny install, zero Node bloat.
2. **React/Remotion (`npx create-video@latest`):** Best for reusable animated templates (`1080x1920`, `30fps`), spring animations, and JSON-driven batch rendering of multiple listings.
3. **HTML/CSS + Playwright capture:** Render crisp Arabic RTL typography (native browser HarfBuzz shaping!) into frames and stitch with FFmpeg. This is the cleanest way to guarantee perfect Arabic RTL typography on overlays.

## Design Rules for Real Estate Overlays
- Palette: Max 2 brand colors + neutral dark scrim (`rgba(0,0,0,0.55)`) for legibility over bright interiors.
- Font sizing at `1080x1920`: Headlines `>= 72px`, key numbers `>= 96px`, labels `>= 36px`.
- Safe margins: Top `180px`, Bottom `320px`, Right `140px`, Left `60px`.
- Keep every scene readable in `<= 2.5s` on mobile.
