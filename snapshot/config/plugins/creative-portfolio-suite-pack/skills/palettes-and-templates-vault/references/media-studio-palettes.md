# Curated Studio & Media Portfolio Color Palettes (HEX + OKLCH)

Twelve production-ready, WCAG-verified color systems distilled from Awwwards, Behance, Dribbble, Coolors, Color Hunt, `ui-ux-pro-max-skill`, and live-extracted studio `DESIGN.md` systems.

## Mandatory Color Engineering Rules
1. **Single-Accent Lock:** Pick ONE palette per project and lock its single primary accent across the entire site (`taste-skill` Color Consistency Lock).
2. **WCAG Contrast Floor:** Body copy and placeholders must meet `>= 4.5:1` against their surface; display headings (`>= 24px` or `18.66px` bold) and UI borders must meet `>= 3:1`.
3. **Zero Unprompted Slop Palettes:** Never default to purple-blue-cyan AI glows or generic warm-beige-brass unless explicitly requested by the client brief.
4. **Safe CSS Mixing (`modern-web-guidance`):** Use `color-mix(in oklab, var(--accent) 85%, white)` for dynamic tints; avoid `in oklch` when mixing near-neutral colors to prevent Chromium's powerless-hue pink/magenta shift.

---

## 1. Cinema Edit-Suite Obsidian & Acid Volt
*Best for: YouTube Automation Agencies, High-Energy Video Editors, Motion Reels (Awwwards darkroom vibe)*

| Role | HEX | OKLCH | Contrast vs Surface | Usage |
|---|---|---|---|---|
| Canvas (`--bg`) | `#0A0A0C` | `oklch(0.145 0.004 285)` | Base | Primary page background |
| Surface (`--surface`) | `#141418` | `oklch(0.192 0.008 285)` | Elevated | Cards, reel frames, inputs |
| Ink Primary (`--fg`) | `#F4F4F6` | `oklch(0.967 0.003 285)` | `18.1:1` on `#0A0A0C` | Headings, primary copy |
| Ink Muted (`--muted`) | `#9898A6` | `oklch(0.685 0.018 285)` | `6.8:1` on `#0A0A0C` | Captions, metadata, timestamps |
| Accent (`--accent`) | `#CCFF00` | `oklch(0.935 0.228 124)` | `16.4:1` on `#0A0A0C` | Primary CTA bg (use `#0A0A0C` text on it!), active playhead, cursor ring |
| Hairline (`--border`) | `#27272E` | `oklch(0.275 0.012 285)` | Structural | 1px editorial dividers |

- **Font Pairing:** `Syne` or `Cabinet Grotesk` (Display) + `Geist` (UI/Body) + `Geist Mono` (Timecodes)
- **Three.js / R3F Lighting Recipe:** Dark void `#0A0A0C` environment, cool rim light `#DCE4FF` (`intensity: 1.4`), sharp lime key rim `#CCFF00` (`intensity: 0.85`), low roughness `0.15` brushed metal.

```css
@theme {
  --color-bg: #0A0A0C;
  --color-surface: #141418;
  --color-fg: #F4F4F6;
  --color-muted: #9898A6;
  --color-accent: #CCFF00;
  --color-accent-ink: #0A0A0C;
  --color-border: #27272E;
}
```

---

## 2. Basement Carbon & Signal Vermilion
*Best for: Creative Dev + 3D Studios, Brutalist Agency Portfolios (inspired by `basement.studio`)*

| Role | HEX | OKLCH | Contrast vs Surface | Usage |
|---|---|---|---|---|
| Canvas (`--bg`) | `#050505` | `oklch(0.115 0 0)` | Base | Absolute carbon stage |
| Surface (`--surface`) | `#161616` | `oklch(0.200 0 0)` | Elevated | Sharp-edged modules & inputs |
| Ink Primary (`--fg`) | `#F2F2F2` | `oklch(0.961 0 0)` | `18.3:1` on `#050505` | Compressed display type & copy |
| Ink Muted (`--muted`) | `#9E9E9E` | `oklch(0.700 0 0)` | `7.5:1` on `#050505` | Secondary index columns |
| Accent (`--accent`) | `#FF4D00` | `oklch(0.658 0.232 36)` | `6.1:1` on `#050505` | Active indicators, focus rings, key CTA |
| Hairline (`--border`) | `#2A2A2A` | `oklch(0.285 0 0)` | Structural | Grid seams (0px border-radius) |

- **Font Pairing:** `Geist` (`-0.04em` display tracking) + `Space Mono` (uppercase UI labels)
- **Three.js / R3F Lighting Recipe:** Studio key `#FFFFFF` (`intensity: 2.0`), warm amber-orange bounce `#FF4D00` (`intensity: 1.1`), sharp specular reflections.

```css
@theme {
  --color-bg: #050505;
  --color-surface: #161616;
  --color-fg: #F2F2F2;
  --color-muted: #9E9E9E;
  --color-accent: #FF4D00;
  --color-accent-ink: #050505;
  --color-border: #2A2A2A;
}
```

---

## 3. A24 Film Noir & Antique Ivory
*Best for: Documentary Filmmakers, Video Directors, High-Prestige Storytelling Houses (inspired by `siena.film`)*

| Role | HEX | OKLCH | Contrast vs Surface | Usage |
|---|---|---|---|---|
| Canvas (`--bg`) | `#000000` | `oklch(0 0 0)` | Base | Cinema screen black |
| Surface (`--surface`) | `#121210` | `oklch(0.180 0.004 95)` | Elevated | Case study drawer & modals |
| Ink Primary (`--fg`) | `#FAF7EF` | `oklch(0.974 0.012 90)` | `19.6:1` on `#000000` | Warm antique paper white text |
| Ink Muted (`--muted`) | `#A39E93` | `oklch(0.703 0.017 86)` | `7.9:1` on `#000000` | Credits, director notes |
| Accent (`--accent`) | `#E03A2D` | `oklch(0.587 0.211 27)` | `4.8:1` on `#000000` | Recording dot, chapter markers |
| Hairline (`--border`) | `#292824` | `oklch(0.278 0.008 90)` | Structural | 2px near-square dividers |

- **Font Pairing:** `PP Neue Montreal` or `Plus Jakarta Sans` + `Instrument Serif` (only if classical film-title aesthetic is desired; otherwise all-grotesque)
- **Three.js / R3F Lighting Recipe:** Warm tungsten key `#FFE8C8` (`intensity: 1.8`), deep shadow contrast, subtle film-grain postprocessing pass.

```css
@theme {
  --color-bg: #000000;
  --color-surface: #121210;
  --color-fg: #FAF7EF;
  --color-muted: #A39E93;
  --color-accent: #E03A2D;
  --color-accent-ink: #FAF7EF;
  --color-border: #292824;
}
```

---

## 4. Swiss Studio Silver & Flame Scarlet
*Best for: 2D/3D Animation Studios, Graphic Design Houses, Art Direction (inspired by `thelinestudio.com`)*

| Role | HEX | OKLCH | Contrast vs Surface | Usage |
|---|---|---|---|---|
| Canvas (`--bg`) | `#DDDEE2` | `oklch(0.896 0.006 264)` | Base | Cool silver-gray studio canvas |
| Surface (`--surface`) | `#F8F8F8` | `oklch(0.979 0 0)` | Elevated | Intro cards & clean gallery frames |
| Ink Primary (`--fg`) | `#0B0B0B` | `oklch(0.145 0 0)` | `14.8:1` on `#DDDEE2` | Monumental display type & prose |
| Ink Muted (`--muted`) | `#4A4B52` | `oklch(0.412 0.013 275)` | `6.5:1` on `#DDDEE2` | Micro-labels & index metadata |
| Accent (`--accent`) | `#FF391E` | `oklch(0.630 0.237 29)` | `4.6:1` on `#F8F8F8` (use `#0B0B0B` or `#FFFFFF` on `#FF391E` large CTA) | Active nav, bookend footer band |
| Hairline (`--border`) | `#B9BBC2` | `oklch(0.790 0.010 264)` | Structural | Sharp grid rules |

- **Font Pairing:** `Satoshi` or `DM Sans` (extreme display scale vs `11px` micro-labels)
- **Three.js / R3F Lighting Recipe:** Bright softbox environment (`intensity: 1.5`), matte ceramic materials (`roughness: 0.45`), crisp contact shadows on `#DDDEE2` floor.

```css
@theme {
  --color-bg: #DDDEE2;
  --color-surface: #F8F8F8;
  --color-fg: #0B0B0B;
  --color-muted: #4A4B52;
  --color-accent: #FF391E;
  --color-accent-ink: #0B0B0B;
  --color-border: #B9BBC2;
}
```

---

## 5. International Klein Editorial
*Best for: Graphic Designers, Brand Identity Studios, Social Campaign Directors*

| Role | HEX | OKLCH | Contrast vs Surface | Usage |
|---|---|---|---|---|
| Canvas (`--bg`) | `#F7F7F5` | `oklch(0.975 0.003 106)` | Base | Gallery off-white canvas |
| Surface (`--surface`) | `#EAEAE4` | `oklch(0.935 0.008 106)` | Elevated | Hover panels & specimen trays |
| Ink Primary (`--fg`) | `#101012` | `oklch(0.172 0.005 285)` | `17.8:1` on `#F7F7F5` | Crisp ink typography |
| Ink Muted (`--muted`) | `#52525B` | `oklch(0.442 0.015 285)` | `7.1:1` on `#F7F7F5` | Body annotations & captions |
| Accent (`--accent`) | `#0038FF` | `oklch(0.478 0.291 264)` | `6.8:1` on `#F7F7F5` | Primary buttons (`#FFFFFF` text), active tabs, Klein highlight |
| Hairline (`--border`) | `#D4D4CE` | `oklch(0.865 0.008 106)` | Structural | Swiss typographic rules |

- **Font Pairing:** `General Sans` or `Outfit` + `IBM Plex Mono`
- **Three.js / R3F Lighting Recipe:** Daylight HDRI studio, glossy acrylic & cobalt-tinted glass refraction (`transmission: 0.9`, `ior: 1.5`).

```css
@theme {
  --color-bg: #F7F7F5;
  --color-surface: #EAEAE4;
  --color-fg: #101012;
  --color-muted: #52525B;
  --color-accent: #0038FF;
  --color-accent-ink: #FFFFFF;
  --color-border: #D4D4CE;
}
```

---

## 6. Broadcast Darkroom & Amber Tally
*Best for: YouTube Automation Studios, Podcast & Video Networks, Social Content Factories*

| Role | HEX | OKLCH | Contrast vs Surface | Usage |
|---|---|---|---|---|
| Canvas (`--bg`) | `#0B0C0E` | `oklch(0.153 0.005 258)` | Base | Control-room slate black |
| Surface (`--surface`) | `#15171C` | `oklch(0.205 0.011 262)` | Elevated | Channel cards & thumbnail preview dock |
| Ink Primary (`--fg`) | `#F2F0EC` | `oklch(0.956 0.006 84)` | `17.2:1` on `#0B0C0E` | Headlines & clear copy |
| Ink Muted (`--muted`) | `#9CA3AF` | `oklch(0.714 0.019 261)` | `7.3:1` on `#0B0C0E` | Format tags & secondary metadata |
| Accent (`--accent`) | `#F59E0B` | `oklch(0.769 0.171 70)` | `9.2:1` on `#0B0C0E` | Broadcast tally accent, primary CTA (`#0B0C0E` ink) |
| Hairline (`--border`) | `#262A34` | `oklch(0.285 0.018 262)` | Structural | Rack-unit dividers |

- **Font Pairing:** `Archivo` or `Space Grotesk` (only if industrial broadcast tone fits) + `JetBrains Mono`
- **Three.js / R3F Lighting Recipe:** Cool monitor key `#93C5FD` (`intensity: 0.8`) + warm amber rim `#F59E0B` (`intensity: 1.6`).

```css
@theme {
  --color-bg: #0B0C0E;
  --color-surface: #15171C;
  --color-fg: #F2F0EC;
  --color-muted: #9CA3AF;
  --color-accent: #F59E0B;
  --color-accent-ink: #0B0C0E;
  --color-border: #262A34;
}
```

---

## 7. Cold Luxury Chrome & Smoke
*Best for: High-End Commercial Production, Automotive/Tech Product 3D Studios*

| Role | HEX | OKLCH | Contrast vs Surface | Usage |
|---|---|---|---|---|
| Canvas (`--bg`) | `#0C0E12` | `oklch(0.162 0.010 264)` | Base | Deep smoke slate |
| Surface (`--surface`) | `#171A21` | `oklch(0.220 0.015 264)` | Elevated | Glass/chrome panels |
| Ink Primary (`--fg`) | `#EDF1F7` | `oklch(0.955 0.008 258)` | `16.8:1` on `#0C0E12` | Sharp display & body ink |
| Ink Muted (`--muted`) | `#94A3B8` | `oklch(0.710 0.032 256)` | `7.1:1` on `#0C0E12` | Technical specs |
| Accent (`--accent`) | `#38BDF8` | `oklch(0.754 0.146 232)` | `9.0:1` on `#0C0E12` | Ice-cyan interactive focus (`#0C0E12` button text) |
| Hairline (`--border`) | `#29303D` | `oklch(0.310 0.022 262)` | Structural | Machined aluminum edges |

- **Font Pairing:** `Geist` + `Geist Mono`
- **Three.js / R3F Lighting Recipe:** Chrome `metalness: 0.95`, `roughness: 0.1`, procedural `Environment` lightformers (overhead softbox strip + cool side rim).

```css
@theme {
  --color-bg: #0C0E12;
  --color-surface: #171A21;
  --color-fg: #EDF1F7;
  --color-muted: #94A3B8;
  --color-accent: #38BDF8;
  --color-accent-ink: #0C0E12;
  --color-border: #29303D;
}
```

---

## 8. Creator High-CTR Crimson & Chalk
*Best for: YouTube Growth Consultants, Viral Marketing Agencies, Social Media Managers*

| Role | HEX | OKLCH | Contrast vs Surface | Usage |
|---|---|---|---|---|
| Canvas (`--bg`) | `#FFFFFF` | `oklch(1 0 0)` | Base | Crisp gallery chalk |
| Surface (`--surface`) | `#F4F4F5` | `oklch(0.967 0.002 286)` | Elevated | Thumbnail lab trays |
| Ink Primary (`--fg`) | `#0E0E10` | `oklch(0.165 0.004 285)` | `19.2:1` on `#FFFFFF` | Bold sans headlines |
| Ink Muted (`--muted`) | `#52525B` | `oklch(0.442 0.015 285)` | `7.5:1` on `#FFFFFF` | Supporting labels |
| Accent (`--accent`) | `#D92626` | `oklch(0.556 0.219 27)` | `5.3:1` on `#FFFFFF` | High-CTR crimson (`#FFFFFF` ink on CTA) |
| Hairline (`--border`) | `#E4E4E7` | `oklch(0.919 0.004 286)` | Structural | Clean UI frames |

- **Font Pairing:** `Plus Jakarta Sans` + `Inter`
- **Three.js / R3F Lighting Recipe:** Clean bright studio light, subtle red rim specular on glossy dark play-button geometry.

```css
@theme {
  --color-bg: #FFFFFF;
  --color-surface: #F4F4F5;
  --color-fg: #0E0E10;
  --color-muted: #52525B;
  --color-accent: #D92626;
  --color-accent-ink: #FFFFFF;
  --color-border: #E4E4E7;
}
```

---

## 9. Botanical Studio Forest & Electric Mint
*Best for: Modern Lifestyle Marketing, Creator Economy Brands, Fresh Digital Agencies*

| Role | HEX | OKLCH | Contrast vs Surface | Usage |
|---|---|---|---|---|
| Canvas (`--bg`) | `#0B1410` | `oklch(0.181 0.022 158)` | Base | Deep forest canvas |
| Surface (`--surface`) | `#13211B` | `oklch(0.240 0.028 158)` | Elevated | Case study containers |
| Ink Primary (`--fg`) | `#F0F5F2` | `oklch(0.964 0.009 155)` | `16.7:1` on `#0B1410` | Primary typography |
| Ink Muted (`--muted`) | `#94ABA0` | `oklch(0.720 0.032 158)` | `7.2:1` on `#0B1410` | Secondary copy |
| Accent (`--accent`) | `#34D399` | `oklch(0.785 0.156 163)` | `9.8:1` on `#0B1410` | Electric mint CTA (`#0B1410` text) |
| Hairline (`--border`) | `#21382E` | `oklch(0.325 0.035 158)` | Structural | Subtle botanical borders |

- **Font Pairing:** `Satoshi` + `IBM Plex Mono`
- **Three.js / R3F Lighting Recipe:** Frosted emerald glass refraction with soft mint key light `#34D399`.

```css
@theme {
  --color-bg: #0B1410;
  --color-surface: #13211B;
  --color-fg: #F0F5F2;
  --color-muted: #94ABA0;
  --color-accent: #34D399;
  --color-accent-ink: #0B1410;
  --color-border: #21382E;
}
```

---

## 10. Chromatic Print Shop (Paper + Cobalt + Chili)
*Best for: Graphic Design, Packaging, Merch, Poster & Illustration Portfolios*

| Role | HEX | OKLCH | Contrast vs Surface | Usage |
|---|---|---|---|---|
| Canvas (`--bg`) | `#F4F3EE` | `oklch(0.962 0.008 98)` | Base | Uncoated print stock |
| Surface (`--surface`) | `#E6E4DC` | `oklch(0.916 0.012 96)` | Elevated | Specimen & archive shelves |
| Ink Primary (`--fg`) | `#141414` | `oklch(0.191 0 0)` | `16.4:1` on `#F4F3EE` | Heavy grotesque headlines |
| Ink Muted (`--muted`) | `#57534E` | `oklch(0.444 0.011 73)` | `6.8:1` on `#F4F3EE` | Colophon & print specs |
| Accent (`--accent`) | `#1D4ED8` | `oklch(0.488 0.217 264)` | `6.1:1` on `#F4F3EE` | Cobalt primary action (`#FFFFFF` text) |
| Hairline (`--border`) | `#CCC9BE` | `oklch(0.830 0.015 95)` | Structural | Registration grid rules |

- **Font Pairing:** `Cabinet Grotesk` + `JetBrains Mono`
- **Three.js / R3F Lighting Recipe:** Matte paper PBR (`roughness: 0.85`), warm daylight directional light casting soft orthographic paper-stack shadows.

```css
@theme {
  --color-bg: #F4F3EE;
  --color-surface: #E6E4DC;
  --color-fg: #141414;
  --color-muted: #57534E;
  --color-accent: #1D4ED8;
  --color-accent-ink: #FFFFFF;
  --color-border: #CCC9BE;
}
```

---

## 11. Brutalist Concrete & Laser Magenta
*Best for: Music/Culture Media Agencies, Experimental 3D & Shader Portfolios*

| Role | HEX | OKLCH | Contrast vs Surface | Usage |
|---|---|---|---|---|
| Canvas (`--bg`) | `#101012` | `oklch(0.172 0.005 285)` | Base | Concrete darkroom |
| Surface (`--surface`) | `#1C1C20` | `oklch(0.228 0.008 285)` | Elevated | Shader viewport & project slabs |
| Ink Primary (`--fg`) | `#EAEAEA` | `oklch(0.937 0 0)` | `15.9:1` on `#101012` | Crisp monochrome ink |
| Ink Muted (`--muted`) | `#9A9AA6` | `oklch(0.692 0.015 285)` | `6.7:1` on `#101012` | Technical annotations |
| Accent (`--accent`) | `#FF2A6D` | `oklch(0.635 0.256 12)` | `5.3:1` on `#101012` | High-contrast laser magenta (`#0A0A0C` or `#FFFFFF` large text; use `#0A0A0C` on `#FF2A6D` for `4.6:1`+) |
| Hairline (`--border`) | `#2E2E36` | `oklch(0.305 0.014 285)` | Structural | Brutalist exposed borders |

- **Font Pairing:** `Syne` + `Geist Mono`
- **Three.js / R3F Lighting Recipe:** Iridescent shader rim (`#FF2A6D`) over matte obsidian geometry.

```css
@theme {
  --color-bg: #101012;
  --color-surface: #1C1C20;
  --color-fg: #EAEAEA;
  --color-muted: #9A9AA6;
  --color-accent: #FF2A6D;
  --color-accent-ink: #0A0A0C;
  --color-border: #2E2E36;
}
```

---

## 12. Cloud Dancer Quiet Luxury & Deep Pine
*Best for: High-Ticket Brand Strategy, Luxury Social & Creative Direction Studios*

| Role | HEX | OKLCH | Contrast vs Surface | Usage |
|---|---|---|---|---|
| Canvas (`--bg`) | `#F5F4F0` | `oklch(0.966 0.006 96)` | Base | Travertine / Cloud Dancer stone |
| Surface (`--surface`) | `#E7E5DD` | `oklch(0.920 0.011 96)` | Elevated | Editorial callouts |
| Ink Primary (`--fg`) | `#161616` | `oklch(0.200 0 0)` | `16.2:1` on `#F5F4F0` | Authoritative typography |
| Ink Muted (`--muted`) | `#57554E` | `oklch(0.451 0.012 90)` | `6.8:1` on `#F5F4F0` | Supporting copy |
| Accent (`--accent`) | `#1F4E3D` | `oklch(0.390 0.068 163)` | `9.2:1` on `#F5F4F0` | Deep architectural pine (`#FFFFFF` CTA ink) |
| Hairline (`--border`) | `#D3D0C5` | `oklch(0.855 0.014 96)` | Structural | Subtle architectural seams |

- **Font Pairing:** `PP Editorial New` (only for explicit luxury editorial direction) + `Sohne` / `Geist`
- **Three.js / R3F Lighting Recipe:** Warm natural daylight HDRI, matte travertine & brushed anodized metal accents.

```css
@theme {
  --color-bg: #F5F4F0;
  --color-surface: #E7E5DD;
  --color-fg: #161616;
  --color-muted: #57554E;
  --color-accent: #1F4E3D;
  --color-accent-ink: #FFFFFF;
  --color-border: #D3D0C5;
}
```
