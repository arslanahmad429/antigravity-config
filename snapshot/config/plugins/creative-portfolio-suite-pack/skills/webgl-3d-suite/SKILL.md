---
name: webgl-3d-suite
description: "Production 3D web engineering suite for Three.js (r186+), React Three Fiber (v9), Drei (v10), GLSL & TSL Shaders, WebGPU, Postprocessing, Spline, Rive, Blender-to-glTF pipelines, PBR studio lighting, liquid glass, and interactive 3D hero artifacts."
---

# WebGL & 3D Engineering Suite

Use this skill whenever adding interactive 3D models, procedural WebGL scenes, custom GLSL/TSL shaders, Spline/Rive canvases, or tactile studio lighting to a portfolio or web experience.

## Mandatory 3D Craft & Performance Rules

1. **DPR & Frame-Budget Lock:** Clamp `<Canvas dpr={[1, 2]}>`, use `IntersectionObserver` to pause off-screen canvases (`frameloop={inView ? "always" : "demand"}`), and never block initial Hero LCP behind a heavy 3D bundle (render an SSR/HTML poster `<img>` immediately inside `<Suspense>`).
2. **Smooth Pointer Physics:** Damp pointer-driven rotation/parallax with `maath.easing.damp3` or exponential lerp inside `useFrame(_, delta)` so motion stays frame-rate independent. Never store continuous mouse or frame state in React `useState`.
3. **Graceful Fallback:** Honor `prefers-reduced-motion: reduce` and WebGL context loss with a clean static 2D visual fallback.
4. **Asset Pipeline Discipline:** Compress `.glb` meshes with Draco/Meshopt (`gltf-transform`) and cap textures for web delivery. Dispose custom geometries, materials, and render targets on unmount.

## Progressive Reference Loading

Load only the exact sub-skill file(s) needed for your current task:

### Core Three.js & React Three Fiber (`CloudAI-X/threejs-skills`)
- **Fundamentals & Scene Setup:** [references/threejs-skills/threejs-fundamentals.md](references/threejs-skills/threejs-fundamentals.md)
- **React Three Fiber v9 & Drei v10:** [references/threejs-skills/threejs-react-three-fiber.md](references/threejs-skills/threejs-react-three-fiber.md)
- **Custom Geometry & Procedural Meshes:** [references/threejs-skills/threejs-geometry.md](references/threejs-skills/threejs-geometry.md)
- **Materials & Physical/Transmission Glass:** [references/threejs-skills/threejs-materials.md](references/threejs-skills/threejs-materials.md)
- **Studio Lighting & HDRI Environments:** [references/threejs-skills/threejs-lighting.md](references/threejs-skills/threejs-lighting.md)
- **Textures & Color Management:** [references/threejs-skills/threejs-textures.md](references/threejs-skills/threejs-textures.md)
- **GLSL & TSL Node Shaders:** [references/threejs-skills/threejs-shaders.md](references/threejs-skills/threejs-shaders.md)
- **Postprocessing (Bloom, DOF, ToneMapping):** [references/threejs-skills/threejs-postprocessing.md](references/threejs-skills/threejs-postprocessing.md)
- **Loaders (glTF, Draco, KTX2):** [references/threejs-skills/threejs-loaders.md](references/threejs-skills/threejs-loaders.md)
- **Asset Pipeline Optimization:** [references/threejs-skills/threejs-asset-pipeline.md](references/threejs-skills/threejs-asset-pipeline.md)
- **Raycasting & Pointer Interaction:** [references/threejs-skills/threejs-interaction.md](references/threejs-skills/threejs-interaction.md)
- **Keyframe & Procedural Animation:** [references/threejs-skills/threejs-animation.md](references/threejs-skills/threejs-animation.md)
- **GPU Performance & Instancing:** [references/threejs-skills/threejs-performance.md](references/threejs-skills/threejs-performance.md)

### Agency 3D Pipelines, Tactile Materials & Interactive Shaders
- **Spline Interactive 3D:** [references/agency-3d-skills/spline-interactive.md](references/agency-3d-skills/spline-interactive.md)
- **Rive Interactive State Machines:** [references/agency-3d-skills/rive-interactive.md](references/agency-3d-skills/rive-interactive.md)
- **Blender Web Export Pipeline:** [references/agency-3d-skills/blender-web-pipeline.md](references/agency-3d-skills/blender-web-pipeline.md)
- **Substance 3D Web Texturing:** [references/agency-3d-skills/substance-3d-texturing.md](references/agency-3d-skills/substance-3d-texturing.md)
- **Web3D Multi-Library Integration:** [references/agency-3d-skills/web3d-integration-patterns.md](references/agency-3d-skills/web3d-integration-patterns.md)
- **Three.js Scroll Worlds:** [references/agency-3d-skills/mengto-build-threejs-scroll-worlds.md](references/agency-3d-skills/mengto-build-threejs-scroll-worlds.md)
- **Lighting a Three.js Workspace:** [references/agency-3d-skills/mengto-light-a-threejs-workspace.md](references/agency-3d-skills/mengto-light-a-threejs-workspace.md)
- **Camera Lenses & Focal Length Control:** [references/agency-3d-skills/mengto-control-camera-lenses.md](references/agency-3d-skills/mengto-control-camera-lenses.md)
- **3D Orbit Inspect Demo:** [references/agency-3d-skills/mengto-3d-orbit-inspect-demo.md](references/agency-3d-skills/mengto-3d-orbit-inspect-demo.md)
- **3D Retina Resolution Crispness:** [references/agency-3d-skills/mengto-3d-retina-resolution.md](references/agency-3d-skills/mengto-3d-retina-resolution.md)
- **3D Metal Material Craft:** [references/agency-3d-skills/mengto-3d-metal-material.md](references/agency-3d-skills/mengto-3d-metal-material.md)
- **Hover Particle Dissolve:** [references/agency-3d-skills/mengto-hover-particle-dissolve.md](references/agency-3d-skills/mengto-hover-particle-dissolve.md)
- **Refract Liquid Glass:** [references/agency-3d-skills/mengto-refract-liquid-glass.md](references/agency-3d-skills/mengto-refract-liquid-glass.md)
- **Shade Glass Button Press:** [references/agency-3d-skills/mengto-shade-glass-button-press.md](references/agency-3d-skills/mengto-shade-glass-button-press.md)
- **Shader Cursor Ripples:** [references/agency-3d-skills/mengto-shaders-cursor-ripples.md](references/agency-3d-skills/mengto-shaders-cursor-ripples.md)
- **Liquid Metal Border:** [references/agency-3d-skills/mengto-liquid-metal-border.md](references/agency-3d-skills/mengto-liquid-metal-border.md)
