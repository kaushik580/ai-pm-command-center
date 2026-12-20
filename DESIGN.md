# Design System — AI PM Studio

## Direction & World
Precision analytical workbench (**Operate** mode). Chrome recedes so customer evidence, PRD prose, and pass/fail regression diffs lead.

## Typography
- **UI & Prose:** `IBM Plex Sans` (400, 500, 600, 700). Body reading measure capped at `68ch` (`line-height: 1.65`). Headings use `text-wrap: balance`, `-0.025em` tracking, and greater top margin than bottom margin.
- **Data & Measurement:** `IBM Plex Mono` (500, 600) with `font-variant-numeric: tabular-nums slashed-zero` applied strictly to scores, latencies, IDs, and code—never as decorative uppercase eyebrows.

## Color Roles (OKLCH with Hex Fallbacks)
- **Canvas:** `oklch(98.2% 0.004 195)` (`#F6F8F8`)
- **Elevated Surface:** `#FFFFFF`
- **Subtle Surface:** `oklch(95.8% 0.007 195)` (`#EDF2F2`)
- **Borders:** Subtle `oklch(90.5% 0.009 195)` (`#DCE4E4`), Strong `oklch(83% 0.014 195)` (`#BCCACA`)
- **Ink:** Primary `oklch(20% 0.018 205)` (`#101A1C`), Secondary `oklch(40% 0.02 205)` (`#3A4B4E`), Muted `oklch(49% 0.018 205)` (`#536568`)
- **Primary Action:** Deep Mineral Teal `oklch(47% 0.085 190)` (`#0D6966`), Hover `oklch(39% 0.075 190)` (`#09524F`)
- **Semantic Status Pills:** Hue-matched foregrounds on tinted surfaces (Forest `#115E38` on `#E3F6EC`, Amber `#7C4308` on `#FEF1DC`, Crimson `#8C1D28` on `#FCE8EA`).

## Elevation, Spacing & Anti-Slop Rules
- **4px Spacing Base:** `4, 8, 12, 16, 20, 24, 32px`.
- **Single Elevation:** `1px solid` hairline border on `14px`-radius panels with `box-shadow: none`. No cards nested inside cards.
- **Refused Patterns:** No eyebrows/kickers above headings, no `border-left` accent bars on rounded boxes, no emoji icons, no 4-card hero-metric templates (use `.ledger-strip`).
