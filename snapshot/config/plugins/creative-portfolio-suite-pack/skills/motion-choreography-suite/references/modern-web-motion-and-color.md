# Modern Web Motion, Scroll Choreography & Color Guide

Synthesized from official **Modern Web Guidance** (`scrollytelling`, `same-document-transitions`, `motion`, `color`) for high-craft creative portfolios and media agency sites.

---

## 1. CSS Scroll-Driven Animations & Scrollytelling

Use CSS Scroll-Driven Animations (`animation-timeline: scroll()`, `view()`, `animation-range`) for scroll-bound progress bars, parallax depth, and chapter reveals without main-thread JS scroll listeners.

### Mandatory Rules
1. **Strict `@supports` Guard:** Always include BOTH conditions so browsers with partial support do not activate broken timelines:
   ```css
   @supports ((animation-timeline: scroll()) and (animation-range: 0% 100%)) {
     html {
       timeline-scope: --chapter-1, --chapter-2;
     }
     .chapter-trigger {
       view-timeline: --chapter-1 block;
     }
     .chapter-stage {
       animation: stage-enter auto linear both;
       animation-timeline: --chapter-1;
       animation-range: entry 20% cover 50%;
     }
   }
   ```
2. **Declaration Order:** Always place `animation-timeline` and `animation-range` **after** the `animation` shorthand property, otherwise the shorthand resets `animation-timeline` to `auto`.
3. **No Polyfill Package:** Do **not** install `scroll-timeline-polyfill`. For non-essential decorative scroll effects, treat native CSS scroll-driven animations as progressive enhancement. When a fallback is required for critical narrative transitions, use an `IntersectionObserver` with stepped thresholds (`Array.from({length: 101}, (_, i) => i / 100)`) gated behind a JS-added class so content stays visible if JS fails.
4. **Compositor-Only Properties:** Animate `transform`, `translate`, `scale`, `rotate`, `opacity`, `clip-path`, and `filter`. Avoid animating `width`, `height`, `top`, `left`, or layout properties.

---

## 2. Same-Document View Transitions (SPA & Case Study Morphs)

Use the View Transitions API (`document.startViewTransition()`) to morph project thumbnails, editorial headlines, or showreel frames cleanly into full case-study views.

### Implementation Contract
```javascript
function openCaseStudy(cardEl, updateDOM) {
  if (!document.startViewTransition) {
    updateDOM();
    document.getElementById('case-study-title')?.focus();
    return;
  }
  cardEl.classList.add('is-transitioning');
  const transition = document.startViewTransition(() => updateDOM());
  transition.finished.finally(() => {
    document.getElementById('case-study-title')?.focus();
    cardEl.classList.remove('is-transitioning');
  });
}
```

### Mandatory Rules
1. **Strict Uniqueness:** At most **one** element before and **one** element after may hold a given `view-transition-name`. Duplicate active names cause the browser to skip the transition immediately. Clean up temporary `view-transition-name` classes in `transition.finished.finally(...)`.
2. **Prevent Text Aspect-Ratio Stretching:** Set `width: fit-content;` on morphed headings across both list and detail views. For aspect-ratio-changing media, set `height: 100%;` on `::view-transition-old(hero)` and `::view-transition-new(hero)`.
3. **Focus Management:** View transitions do not move keyboard focus automatically. Always shift focus programmatically to the newly revealed heading (`tabindex="-1"`) after DOM update or `transition.finished`.
4. **Keep Active Animations Out:** Avoid putting `view-transition-name` on elements mid-loop animation because snapshots freeze during morphs.

---

## 3. Motion Performance & Reduced-Motion Craft

1. **Discrete Entry/Exit Transitions:** Use `transition-behavior: allow-discrete`, `@starting-style`, and `overlay` for `<dialog>` and `[popover]` showreel modals and menus. Always declare `transition-behavior: allow-discrete;` after the `transition` shorthand.
2. **Scoped Reduced-Motion Rules (Never Global `0.01ms`):**
   - Never apply `* { animation-duration: 0.01ms !important; }`.
   - For decorative/looping motion, default to static and opt in with `@media (prefers-reduced-motion: no-preference)`.
   - For functional motion that should slow down instead of vanish, adjust duration inside `@media (prefers-reduced-motion: reduce)`.
   - Never leave elements stuck at `opacity: 0` when motion is disabled.
3. **Pause Control & Seizure Safety:** Any auto-running marquee, reel carousel, or ambient animation lasting longer than 5 seconds needs a visible keyboard-accessible Pause/Play `<button>` (without `aria-pressed` if the label toggles between "Pause" and "Play"). Never flash faster than 3 times per second.
4. **Clip/Mask Focus Rule:** `clip-path` and `mask-image` clip the element's own focus ring. Draw focus outlines on an unclipped parent wrapper when interactive elements use clipped reveals.
5. **JS Animation Events:** Prefer `event.animation` on `AnimationEvent` / `TransitionEvent`, and guard `animationend` / `transitionend` listeners when `element.getAnimations()` is empty (e.g., under reduced motion).

---

## 4. Perceptual Color, OKLCH Mixing & Contrast Compliance

1. **WCAG Minimums:**
   - Body copy and placeholders: `>= 4.5:1` contrast ratio.
   - Large display headings (`>= 24px` or `>= 18.66px` bold) and UI boundaries/icons: `>= 3:1` contrast ratio.
   - Never use color alone for active states or validation: pair with iconography, weight, or underline/shape cues.
2. **Safe Dynamic Tints (`in oklab`, NEVER `in oklch` with Neutrals):**
   - Prefer explicit predefined tokens first.
   - When mixing dynamically with white or black, use `color-mix(in oklab, var(--accent) 85%, white)` instead of `in oklch`. Mixing low-chroma neutrals (`chroma < 0.02`) in `oklch` triggers a Chromium powerless-hue bug (`0deg` unintended pink/magenta cast).
   - If adjusting lightness in `oklch(from var(--accent) ...)`, keep adjustments conservative (`<= 30%`) and pair with `color-mix(in oklab, ..., white)` to stay in gamut.
3. **Dual Theme & Forced Colors:** Pair `color-scheme: light dark` with CSS tokens so native scrollbars and form controls match the active surface. In `@media (forced-colors: active)`, replace shadow-only or gradient-only borders with `1px solid` outlines using system keywords (`CanvasText`, `Highlight`).
