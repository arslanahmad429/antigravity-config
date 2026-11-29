# Media, Marketing, Graphic Design & YouTube Automation Portfolio Patterns

Design and engineering playbook for client portfolios where **the website itself is the proof of creative taste, motion craft, and visual authority**.

---

## 1. Core Positioning Principle

A media, marketing, graphic design, or YouTube automation studio cannot look like a SaaS landing page. Avoid centered-gradient heroes, 3-column generic icon cards, fake terminal windows, and fabricated metrics. Instead:
- Treat every viewport section as a **showcase artifact**: reel playback, interactive packaging inspection, tactile 3D objects, or editorial brand spreads.
- Enforce **strict anti-slop honesty** (`antislop` R-17, R-18, R-38): never invent view counts, subscriber totals, CTR percentages, or testimonials. When client numbers are not yet supplied, mark slots cleanly as `[REAL DATA]` or omit numeric badges entirely.

---

## 2. Signature Interactive Patterns (Use Selectively, Max 4-5 Layout Families Per Page)

### Pattern A: The "Reel-First" Kinetic Hero
- **Structure:** Asymmetric split or full-bleed darkroom stage (`min-h-[100dvh]`, `pt-24` max).
- **Visual Hook:** Muted, compressed `.webm` / `.mp4` (or poster-backed HLS) sizzle reel framed inside a sharp architectural viewport, paired with a magnetic cursor pill (`Watch Reel` with runtime duration) that opens a keyboard-accessible `<dialog>` theater player with sound.
- **3D Layer:** Optional subtle R3F ambient layer (camera lens glass prism, metallic play-symbol sculpture, or volumetric studio key-light sweep) reacting smoothly to pointer position via `maath.easing.damp3`.

### Pattern B: YouTube Packaging & A/B Thumbnail Lab
For YouTube automation, channel management, and thumbnail designers:
- **Interactive Before/After Slider:** Let visitors drag a vertical divider across a raw/original thumbnail vs redesigned high-CTR packaging, inspecting composition, focal contrast, and typography legibility at 100% and 168x94px (simulated YouTube sidebar scale!).
- **Feed Context Toggle:** Switch preview mode between **Home Feed**, **Suggested Sidebar**, and **Mobile Dark/Light Theme** so prospective clients see how thumbnails perform inside real YouTube surfaces.
- **Retention & Packaging Breakdown Drawer:** Clicking a channel card morphs via View Transitions (`document.startViewTransition`) into a concise breakdown: Hook angle, Packaging thesis, Format cadence, and Deliverables (Thumbnail + Script + Edit + Packaging).

### Pattern C: 9:16 Vertical Short-Form Reel Stage (Reels / Shorts / TikTok)
- **Structure:** Horizontal velocity-skew strip or 3D curved cylinder gallery of `aspect-[9/16]` vertical video frames.
- **Behavior:** Hovering or focusing a frame starts silent preview playback (`playsInline muted loop`) and elevates its metadata rail; un-hovering pauses immediately to conserve GPU/battery. Include keyboard Pause/Play toggle (WCAG 2.2.2) if auto-advancing.

### Pattern D: Tactile 3D Brand & Graphic Design Artifact Stage
For graphic designers, visual identity studios, and creative directors:
- **Procedural / GLB 3D Props:** Render a studio artifact in React Three Fiber: a rotating chrome monolith, layered frosted-glass brand card stack (`MeshPhysicalMaterial` transmission/iridescence), packaging box, vinyl sleeve, or editorial magazine spread with physically based studio lighting (`threejs-lighting`).
- **Specimen Explorer:** Interactive typography and color-token switcher inside a case study showing how a client's brand system scales across posters, social carousels, and channel banners.

### Pattern E: Editorial Case Study Chapters & Hover-Follow Index
- **Index List + Floating Preview:** Clean tabular project directory (Client / Discipline / Year / Format) where hovering or focusing a row smoothly reveals a cursor-following or pinned preview frame with `clip-path` wipe.
- **Discipline Filter Pills:** Instant client-side filtering (`All`, `YouTube Channels`, `Brand Identity`, `Short-Form`, `3D & Motion`) with View Transitions group morphing and an explicit empty state if a filter combination yields zero items (`antislop` R-27).

### Pattern F: Opt-In Studio Audio Feedback (Muted by Default)
- High-end creative studios (e.g., audio-reactive edit suites) often include subtle Web Audio API micro-clicks (camera shutter, timeline scrub tick) on button press or dial drag.
- **Rule:** Always start **muted by default**, expose a clear `Sound: Off / On` toggle in the header, and never auto-play audio on page load.

---

## 3. Navigation, CTA & Conversion Discipline

1. **Single-Line Desktop Nav (`<= 72px` height):** Wordmark + 3-4 links (`Work`, `Reel`, `Capabilities`, `Book Call`) + optional Sound/Theme toggle.
2. **Single Contact CTA Label (`taste-skill` No Duplicate CTA Intent):** Pick ONE label (e.g., `Book a Discovery Call` or `Start a Project`) and reuse it consistently in the nav, hero, and footer.
3. **Interactive Scope / Channel Audit Form:** Instead of a dead generic contact box, offer a real multi-field inquiry form (Channel/Brand URL, Service Focus checkboxes, Timeline selector, Budget tier, inline validation, loading state, and clear confirmation/error feedback).

---

## 4. Anti-Slop Quality Checklist for Creative Portfolios

- [ ] Does the hero fit cleanly inside `100dvh` without pushing the primary CTA below the fold?
- [ ] Are there at most 1 eyebrow per 3 sections (`taste-skill` Eyebrow Restraint)?
- [ ] Are at least 4 distinct layout families used across the page (no repeated 3-card grids or 3+ consecutive zigzags)?
- [ ] Are `<img>` tags free of `hover:scale` / `group-hover:scale` (`impeccable` hard ban)? Animate containers, borders, or clip-path wipes instead.
- [ ] Is every statistic and client claim either verified client data or clearly labeled `[REAL DATA]`?
- [ ] Does the entire site work cleanly via keyboard (`Tab`, `Enter`, `Escape` closing reel modals) and under `prefers-reduced-motion: reduce`?
