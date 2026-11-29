# GitHub Portfolio & Studio Engineering Blueprints (2025/2026)

Architectural teardowns of 14 verified open-source Awwwards, 3D WebGL, GSAP, and creative studio repositories on GitHub, plus the production stack blueprint for building portfolios where the frontend craft itself is the CV.

---

## 1. Flagship Studio & Portfolio Reference Repositories

| Repository | Stack & Core Libraries | What to Study & Borrow |
|---|---|---|
| [`darkroomengineering/satus`](https://github.com/darkroomengineering/satus) | Next.js 16, React 19, TypeScript strict, Tailwind v4, R3F v9, Drei v10, Three `0.187`, `@theatre/core`, `lenis`, `tempus`, `hamo`, `animejs` v4, `@base-ui/react`, `colorjs.io`, `deslop-cli` | Gold-standard agency starter: single unified `tempus` RAF scheduler driving Lenis + R3F + Anime.js, Sanity CMS integration, automated contrast checks, and Playwright + Axe verification |
| [`Ali-Sanati/awwwards-portfolio`](https://github.com/Ali-Sanati/awwwards-portfolio) | React 19, Vite 6, Tailwind v4, R3F v9, Drei v10, Three `0.176`, GSAP `3.13`, `@gsap/react`, `lenis`, `maath` | Cleanest modern SPA portfolio setup: `maath` damping for smooth 3D hero pointer parallax, `@gsap/react` `useGSAP()` cleanup, Lenis scroll sync |
| [`ITomPoland/portfolio-itom`](https://github.com/ITomPoland/portfolio-itom) | React 19, Vite 7, R3F v9, Drei v10, `@react-three/postprocessing`, Three `0.182`, GSAP `3.14`, Sanity CMS, `r3f-perf`, `vara` | Production postprocessing pipeline (`Bloom`, `ToneMapping`), Sanity CMS media pipeline, `vite-plugin-compression`, and live `r3f-perf` frame-budget profiling |
| [`davidhckh/portfolio-2025`](https://github.com/davidhckh/portfolio-2025) | Three.js, Vue, custom WebGL shaders | High-performance asset loading, smooth camera choreography, decoupled WebGL stage behind DOM narrative layers |
| [`Giats2498/giats-portfolio`](https://github.com/Giats2498/giats-portfolio) | Next.js, R3F, GSAP | Multi-phase editorial page transitions, preloader handoff into interactive 3D hero |
| [`MoncyDev/Portfolio-Website`](https://github.com/MoncyDev/Portfolio-Website) | React, Three.js, interactive 3D scenes | Interactive 3D object inspection and scroll-bound camera waypoints |
| [`AliBagheri2079/dennis-snellenberg-portfolio`](https://github.com/AliBagheri2079/dennis-snellenberg-portfolio) | Next.js, Framer Motion, GSAP, Lenis, Tailwind | Benchmark reference for magnetic buttons, directional hover-preview modals, and curved SVG section transitions |
| [`andrewwoan/abigail-bloom-portolio-bokoko33`](https://github.com/andrewwoan/abigail-bloom-portolio-bokoko33) | Vanilla Three.js, GSAP, interactive 3D room | Isometric interactive studio room with clickable monitors/props and smooth day/night lighting transitions |
| [`bizarro/bruno-arizio`](https://github.com/bizarro/bruno-arizio) | Creative direction portfolio architecture | Asymmetric editorial pacing, generous negative space, typography-led case study rhythm |
| [`theringsofsaturn/3D-art-gallery-threejs`](https://github.com/theringsofsaturn/3D-art-gallery-threejs) | Three.js, gallery spatial navigation | Curated 3D exhibition room pattern for showcasing graphic design posters, brand boards, and thumbnails in spatial perspective |
| [`ShowravKormokar/capsule`](https://github.com/ShowravKormokar/capsule) | React, Vite, GSAP, Tailwind | Reverse-engineered Awwwards-grade scroll reveals, kinetic typography, and section pacing |
| [`hetari/portfolio`](https://github.com/hetari/portfolio) | Frontend UI/UX & motion engineering | Minimalist portfolio transitions, crisp typographic grid, clean dark/light surface discipline |
| [`xkintaro/kintarowwwards`](https://github.com/xkintaro/kintarowwwards) | Personal Awwwards-standard portfolio | High-contrast hero staging, disciplined layout rhythm, tactile micro-interactions |
| [`Evavic44/portfolio-ideas`](https://github.com/Evavic44/portfolio-ideas) | Curated portfolio directory | Broad benchmark index for hero hooks, case-study index formats, and creative CV layouts |

---

## 2. Recommended 2026 Production Stack Matrix

Choose **one** of these two clean stacks depending on SEO/CMS needs vs pure interactive showcase:

| Layer | Option A: Editorial + CMS Studio (Next.js App Router) | Option B: Single-Page Interactive Showcase (Vite + React) |
|---|---|---|
| Framework | Next.js 16 + React 19 + TypeScript strict | Vite 6/7 + React 19 + TypeScript strict |
| Styling | Tailwind CSS v4 (`@tailwindcss/postcss`) + CSS tokens from `DESIGN.md` | Tailwind CSS v4 (`@tailwindcss/vite`) + CSS tokens from `DESIGN.md` |
| 3D / WebGL | `three` + `@react-three/fiber` v9 + `@react-three/drei` v10 + `maath` | `three` + `@react-three/fiber` v9 + `@react-three/drei` v10 + `@react-three/postprocessing` |
| Choreography | `gsap` + `@gsap/react` (`ScrollTrigger`) + `lenis` + CSS Scroll-Driven Animations | `gsap` + `@gsap/react` + `motion/react` + `lenis` |
| Page Transitions | Native View Transitions API (`document.startViewTransition`) | Native View Transitions API or `motion/react` `AnimatePresence` |
| Icons | `@phosphor-icons/react` or `@tabler/icons-react` (never default `lucide-react`) | `@phosphor-icons/react` or `@tabler/icons-react` |
| Fonts | `next/font` self-hosted / local WOFF2 | Self-hosted `@font-face` (`font-display: swap`) |

---

## 3. Unified RAF Loop Pattern (Lenis + GSAP ScrollTrigger + R3F)

Never run three uncoordinated `requestAnimationFrame` loops competing for frame time. Synchronize Lenis smooth scroll with GSAP `gsap.ticker`, and keep Three.js `useFrame` lightweight:

```tsx
"use client";
import { useEffect } from "react";
import Lenis from "lenis";
import gsap from "gsap";
import { ScrollTrigger } from "gsap/ScrollTrigger";

gsap.registerPlugin(ScrollTrigger);

export function SmoothScrollController() {
  useEffect(() => {
    const prefersReduced = window.matchMedia("(prefers-reduced-motion: reduce)").matches;
    if (prefersReduced) return;

    const lenis = new Lenis({
      lerp: 0.1,
      smoothWheel: true,
    });

    lenis.on("scroll", ScrollTrigger.update);

    const tick = (time: number) => {
      lenis.raf(time * 1000);
    };

    gsap.ticker.add(tick);
    gsap.ticker.lagSmoothing(0);

    return () => {
      gsap.ticker.remove(tick);
      lenis.destroy();
    };
  }, []);

  return null;
}
```

---

## 4. Recommended Project Folder Topology

```text
src/
├── app/ or pages/          # Routes: /, /work/[slug], /reel
├── components/
│   ├── canvas/             # Isolated 'use client' R3F scenes, lights, shaders, geometries
│   ├── motion/             # GSAP timeline wrappers, split-text reveals, magnetic cursor
│   ├── sections/           # Distinct layout-family sections (HeroReel, CaseStudies, ChannelLab, Process, Contact)
│   └── ui/                 # Accessible primitives (Dialog, FilterTabs, ABSlider, AudioToggle)
├── data/                   # Typed case studies, real media URLs, verified metrics (or [REAL DATA] markers)
├── styles/
│   ├── tokens.css          # Exact CSS variables mapped 1:1 to DESIGN.md
│   └── motion.css          # CSS Scroll-Driven animations + View Transitions + reduced-motion guards
└── lib/                    # WebGL capability detector, media preloader, math/damping helpers
```

---

## 5. GPU, LCP & Accessibility Performance Budget

1. **DPR Clamp:** Always set `<Canvas dpr={[1, 2]}>` on R3F `<Canvas>`. Never render at native `3x` mobile DPR.
2. **Off-Screen Pause:** Pause heavy 3D canvases when scrolled out of the viewport (`frameloop={inView ? "always" : "demand"}`) using `IntersectionObserver`.
3. **Hero LCP Protection:** Render the hero poster `<img>` (with `fetchpriority="high"` and explicit `width`/`height`) immediately in HTML/SSR, then layer the WebGL canvas or `<video>` progressively on top inside `<Suspense>`. Never block First Contentful Paint behind a full-screen 5-second fake preloader.
4. **Asset Compression:** Compress `.glb` meshes with Draco or Meshopt (`gltf-transform`) and textures with KTX2/Basis (`<= 1024px` or `2048px` max).
5. **Graceful Degradation:** Detect WebGL support and `prefers-reduced-motion: reduce`. Fall back cleanly to a high-contrast static composition or crisp 2D image without breaking navigation or CTAs.
6. **Memory Hygiene:** Wrap GSAP setup inside `useGSAP()` (which auto-reverts via `gsap.context()`), and dispose custom Three.js geometries, materials, and render targets on unmount.
