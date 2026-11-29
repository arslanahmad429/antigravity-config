---
name: motion-choreography-suite
description: "Cinematic web motion choreography suite combining official GSAP skills (ScrollTrigger, Timelines, React useGSAP, Plugins, Performance), Lenis unified scroll loops, Framer Motion (motion/react), Barba.js, Anime.js, Lottie, CSS Scroll-Driven Animations, and View Transitions API."
---

# Motion Choreography Suite

Use this skill when designing scroll storytelling, GSAP timelines, Lenis smooth scrolling, View Transitions, kinetic typography, cursor trails, or tactile micro-interactions.

## Mandatory Motion Engineering Rules

1. **Unified Scroll & RAF Loop:** Never run competing `requestAnimationFrame` loops. Sync Lenis to `gsap.ticker` with `gsap.ticker.lagSmoothing(0)` and wrap all React GSAP code in `useGSAP()` for clean teardown.
2. **Compositor-Only Animations:** Animate `transform` (`translate`, `scale`, `rotate`), `opacity`, `clip-path`, and `filter`. Avoid animating layout geometry (`width`, `height`, `top`, `left`).
3. **Purposeful Variety Over Reflexive Fade-Up:** Never apply the identical fade-up entrance to every section. Match motion material to content (e.g., `clip-path` wipe for editorial spreads, scroll-scrubbed object handoff for 3D stages, `document.startViewTransition()` for case-study morphs).
4. **Accessibility & Reduced Motion:** Never apply global `animation-duration: 0.01ms`. Opt in to non-essential motion with `@media (prefers-reduced-motion: no-preference)`, provide keyboard Pause controls for auto-running reels/marquees > 5 seconds, and route focus programmatically after View Transitions.

## Progressive Reference Loading

### Modern Web Platform Standards (`modern-web-guidance`)
- **CSS Scroll-Driven Animations, View Transitions & Color Mixing:** [references/modern-web-motion-and-color.md](references/modern-web-motion-and-color.md)

### Official GreenSock GSAP Skills (`greensock/gsap-skills`)
- **GSAP Overview Index (`llms.txt`):** [references/gsap-official/llms.txt](references/gsap-official/llms.txt)
- **GSAP Core & Tweens:** [references/gsap-official/gsap-core.md](references/gsap-official/gsap-core.md)
- **GSAP Timelines:** [references/gsap-official/gsap-timeline.md](references/gsap-official/gsap-timeline.md)
- **GSAP ScrollTrigger:** [references/gsap-official/gsap-scrolltrigger.md](references/gsap-official/gsap-scrolltrigger.md)
- **GSAP React (`@gsap/react` & `useGSAP`):** [references/gsap-official/gsap-react.md](references/gsap-official/gsap-react.md)
- **GSAP Frameworks (Next.js/Vue/Svelte):** [references/gsap-official/gsap-frameworks.md](references/gsap-official/gsap-frameworks.md)
- **GSAP Plugins (SplitText, Flip, MorphSVG, Draggable):** [references/gsap-official/gsap-plugins.md](references/gsap-official/gsap-plugins.md)
- **GSAP Utils:** [references/gsap-official/gsap-utils.md](references/gsap-official/gsap-utils.md)
- **GSAP Performance:** [references/gsap-official/gsap-performance.md](references/gsap-official/gsap-performance.md)

### Cinematic Storytelling, Smooth Scroll & Micro-Interaction Skills
- **Cinematic GSAP + Lenis Motion System:** [references/cinematic-motion/mengto-cinematic-gsap-lenis-motion-system.md](references/cinematic-motion/mengto-cinematic-gsap-lenis-motion-system.md)
- **Cinematic Scroll Storytelling:** [references/cinematic-motion/mengto-cinematic-scroll-storytelling.md](references/cinematic-motion/mengto-cinematic-scroll-storytelling.md)
- **GSAP ScrollTrigger Storytelling:** [references/cinematic-motion/mengto-gsap-scrolltrigger-storytelling.md](references/cinematic-motion/mengto-gsap-scrolltrigger-storytelling.md)
- **Horizontal Scroll Scenes:** [references/cinematic-motion/mengto-horizontal-scroll-scenes.md](references/cinematic-motion/mengto-horizontal-scroll-scenes.md)
- **Scroll-Scrubbed 3D Object Handoff:** [references/cinematic-motion/mengto-scroll-scrubbed-object-handoff.md](references/cinematic-motion/mengto-scroll-scrubbed-object-handoff.md)
- **Scroll-Scrubbed Visual Sequence:** [references/cinematic-motion/mengto-scroll-scrubbed-visual-sequence.md](references/cinematic-motion/mengto-scroll-scrubbed-visual-sequence.md)
- **Scroll-Scrubbed Word Reveal:** [references/cinematic-motion/mengto-scroll-scrubbed-word-reveal.md](references/cinematic-motion/mengto-scroll-scrubbed-word-reveal.md)
- **Masked Clip Reveal:** [references/cinematic-motion/mengto-masked-reveal.md](references/cinematic-motion/mengto-masked-reveal.md)
- **Marquee Loop:** [references/cinematic-motion/mengto-marquee-loop.md](references/cinematic-motion/mengto-marquee-loop.md)
- **Shader Cursor Trail:** [references/cinematic-motion/mengto-add-shader-cursor-trail.md](references/cinematic-motion/mengto-add-shader-cursor-trail.md)
- **Dither & ASCII Ink Hover:** [references/cinematic-motion/mengto-dither-ascii-ink-hover.md](references/cinematic-motion/mengto-dither-ascii-ink-hover.md)
- **Progressive Blur:** [references/cinematic-motion/mengto-progressive-blur.md](references/cinematic-motion/mengto-progressive-blur.md)
- **Reveal Hover Effect:** [references/cinematic-motion/mengto-reveal-hover-effect.md](references/cinematic-motion/mengto-reveal-hover-effect.md)
- **Framer Motion (`motion/react`):** [references/cinematic-motion/motion-framer.md](references/cinematic-motion/motion-framer.md)
- **Barba.js Page Transitions:** [references/cinematic-motion/barba-js.md](references/cinematic-motion/barba-js.md)
- **Locomotive Scroll:** [references/cinematic-motion/locomotive-scroll.md](references/cinematic-motion/locomotive-scroll.md)
- **Anime.js:** [references/cinematic-motion/animejs.md](references/cinematic-motion/animejs.md)
- **Lottie Animations:** [references/cinematic-motion/lottie-animations.md](references/cinematic-motion/lottie-animations.md)
- **Animated Component Libraries:** [references/cinematic-motion/animated-component-libraries.md](references/cinematic-motion/animated-component-libraries.md)
