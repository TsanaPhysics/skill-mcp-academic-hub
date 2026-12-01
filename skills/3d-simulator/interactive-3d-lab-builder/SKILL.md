---
name: interactive-3d-lab-builder
description: >-
  Upgrades 2D Canvas physics experiments to 3D Virtual Labs with Three.js, A-Frame, Web Audio, MediaPipe AR hand tracking, and live oscilloscopes.
---

# Interactive 3D Lab Builder (Hyper-Realistic & NextGen WebAR Quantum/Physics Edition)

## Overview
This skill guides the agent through architecting and upgrading physics experiments and lecture demonstrations into immersive, hyper-realistic **3D Virtual Laboratories & WebAR Suites**. It features Three.js Physical Based Rendering (PBR), realistic laboratory instrumentation, three unified interaction modes (3D Lab / AR Textbook Marker / Touchless AI Hands), and ultra-transparent glassmorphism HUDs that are 100% responsive across desktop, tablet, and mobile platforms.

---

## The 3 Unified Display & Interaction Modes

Every modern virtual laboratory must provide a 1-click switcher between three distinct modes:

1. **โหมด 1 — 3D เสมือนจริง (Interactive 3D Virtual Lab)**:
   - Full 360-degree rotation, pan, and zoom via Three.js `OrbitControls`.
   - Authentic laboratory apparatus (e.g. Lummer-Pringsheim furnace with cooling fins, Millikan phototube on optical bench rail, digital LED micro-ammeter, laser and lens tubes).
   - Physics-grounded mathematical modeling (e.g. Planck spectral distribution curve with exact peak normalization, Wien's displacement, Stefan-Boltzmann law, Einstein photoelectric equations with retarding stopping voltage).
   - Interactive cutaway views (e.g. revealing internal cavity multiple reflections).

2. **โหมด 2 — AR สแกนหน้าหนังสือ (Book Marker & Image Target AR)**:
   - Enables students to scan the textbook page (MindAR / Image-Target AR) using their device camera.
   - 3D models and holographic graphs pop up floating directly above the printed page.
   - Built-in "AR Simulation Mode" with synthetic textbook backdrop for testing in desktop browsers without physical books.

3. **โหมด 3 — AI ควบคุมด้วยมือไร้สัมผัส (Touchless AI Hand Tracking — MediaPipe Hands)**:
   - Front camera PIP with 21-point hand skeleton tracking (`@mediapipe/hands`).
   - Hand Elevation (Wrist Y): Smooth mapping to primary physics parameters (e.g. Blackbody Temperature $T$, Potential Barrier Height $V_0$).
   - Pinch Gesture (Index tip + Thumb tip): Triggering action pulses (e.g. firing photon bursts, toggling switches).
   - Built-in "ทดสอบ Gesture อัตโนมัติ" fallback button for environments where camera permissions are restricted.

---

## Core UI / UX Architectural Rules

1. **Ultra Glassmorphism & High Transparency**:
   - Background: `rgba(6, 12, 28, 0.42)` with `backdrop-filter: blur(24px) saturate(190%)`.
   - Luminous borders: `border: 1px solid rgba(0, 240, 255, 0.20)`.
   - The 3D scene, grid, and lighting must remain visible and shine through the panels.

2. **Collapsible HUD Sidebars & Floating Dock**:
   - Left panel collapse button `◀` slides left to `transform: translateX(calc(-100% - 24px));`.
   - Right panel collapse button `▶` slides right to `transform: translateX(calc(100% + 24px));`.
   - When collapsed, floating edge pill buttons appear: `⚙️ แผงควบคุม ▶` and `◀ 📊 การวัด`.
   - Top navbar features a 1-click **Zen Mode** button (`👁️ ย่อทุกบาร์`) and `H` keyboard shortcut to clear all HUDs for pure cinematic 3D observation.

3. **Balanced Typography & Zero Word-Wrapping**:
   - Panel widths: `clamp(260px, 23vw, 310px)`.
   - Telemetry metrics: Flexbox layout with `justify-content: space-between`, `white-space: nowrap`, and concise labels so values never wrap awkwardly.
   - Strict Zero-Colon rule in all Thai text (never use `:` immediately after Thai words; use spaces or `----`).

4. **Multi-Platform Responsiveness**:
   - Desktop (> 1024px): Spacious two-sided glass panels flanking the central 3D scene.
   - Tablet (768px - 1024px): Compact 250px panels with auto-adjusted font sizing.
   - Mobile (<= 640px): Top navbar converts to compact icons; panels stack into touch-friendly slide drawers with larger touch targets; PIP camera scales to 130px.

---

## Physical Fidelity & PBR Standards

1. **Materials**:
   - Stainless steel / Titanium: `MeshStandardMaterial` (`metalness: 0.85`, `roughness: 0.25`).
   - Evacuated glass: `MeshPhysicalMaterial` (`transmission: 0.95`, `roughness: 0.05`, `ior: 1.54`, `transparent: true`).
   - Polished brass: `MeshStandardMaterial` (`color: 0xd97706`, `metalness: 0.85`, `roughness: 0.25`).
   - Emissive glow: `emissiveIntensity` dynamically modulated by temperature or voltage.

2. **Numerical & Mathematical Precision**:
   - Exact physical constants in SI / eV units ($h, c, k_B, \sigma, b$).
   - Avoid rounding or numerical instability by clamping exponents and normalizing peak heights mathematically.

---

## Quantum Physics & Spectroscopy Simulation Protocols

1. **Blackbody & Radiation Spectrum Standard**:
   - **Continuous CIE Spectrum**: The wavelength ribbon must use continuous CIE physical spectral color mapping across 380 nm - 750 nm (Violet to Deep Red) rather than discrete blocks.
   - **True Color Temperature (Planckian Locus)**: Compute chromaticity coordinates for temperature $T$ (Kang/Charity algorithm) to colorize the cavity glow, reflected light, and a live HUD color swatch badge.
   - **Historical Theories Comparison**: Provide toggleable 3D curves comparing:
     - Planck's Law: $u(\lambda) \propto \lambda^{-5} / (e^{hc/\lambda kT} - 1)$ (full quantum ribbon).
     - Rayleigh-Jeans Law: $u_{\text{RJ}} \propto 1/\lambda^4$ (amber dashed curve demonstrating the Ultraviolet Catastrophe).
     - Wien's Law: $u_{\text{Wien}} \propto \lambda^{-5} e^{-C/\lambda T}$ (cyan dashed curve).
     - Wien's Displacement Pin: $\lambda_{\max} \cdot T = 2.898 \times 10^{-3}\ \text{m}\cdot\text{K}$ sliding with temperature.
   - **Visible Spectrum Boundary Markers**: Add vertical curtain guidelines indicating the human-visible band [380 nm, 750 nm].

2. **Grounded Optical Apparatus**:
   - Never render floating or unanchored light beams or cones.
   - Light sources must be housed in physical laboratory instruments (e.g. Monochromator Arc Lamp with cooling fins, chrome mounting post, brass locking clamps, and collimator snout).
   - Volumetric photon beams must emerge directly from the instrument snout and terminate on a target with a glowing strike spot.

3. **Wave-Particle Duality & Wavefunction Collapse Protocol**:
   - Individual quantum events must accumulate point-by-point on a phosphor screen (e.g. 4,000 particles) to demonstrate how statistical certainty emerges from individual indeterminism.
   - Which-Way detection must explicitly demonstrate quantum decoherence and wavefunction collapse by setting the quantum cross-term $2\operatorname{Re}(\psi_1^* \psi_2) \to 0$, collapsing the fringe pattern into two classical ballistic particle bands behind the slits.

4. **Schrödinger Wave Mechanics Protocol (Lab 03+)**:
   - Time-Dependent Schrödinger Equation (TDSE) simulations must visualize the full complex wavefunction $\psi(x, t) = \operatorname{Re}(\psi) + i\operatorname{Im}(\psi)$.
   - Render $\psi(x, t)$ as a 3D Phase Ribbon / Helix where width is $|\psi|^2$, height is $\operatorname{Re}(\psi)$, and depth is $\operatorname{Im}(\psi)$.
   - Demonstrate dispersion (spreading of the Gaussian wavepacket over time) and transmission/reflection at potential steps and barriers.

5. **3D AFM & Nanomechanics Research Presets Protocol (`sim08_nanomechanics_3d.html`)**:
   - Integrate verified empirical nanotechnology research presets of **Asst. Prof. Dr. Chewa Thassana** (`https://scholar.google.com/citations?user=jJz3B6AAAAAJ&hl=en`) via `#dockBtnChewaResearch` and `#chewaResearchModal`:
     1. **`zno_chilli`**: Sweet Chilli cell wall reinforced with optimal $20\text{ mg}$ $\text{ZnO NPs}$ (Thassana et al., 2018, *AJSTR*, 21(3), 51–57; stem height $22.36 \pm 0.70\text{ cm}$, $+12.93\%$, $\%\text{CV} = 3.13\%$; $E = 42.5\text{ MPa}, R = 25\text{ nm}, F = 2.8\text{ nN}$).
     2. **`ni3fen_film`**: $\text{Ni}_3\text{FeN}$ nanocrystalline $\text{fcc}$ $(200)$ thin film grown by reactive gas timing RF magnetron sputtering (Techitdheera, Thassana et al., 2010, *IEEE INEC*, 1151–1152; $E = 185.0\text{ MPa}, R = 15\text{ nm}, F = 5.5\text{ nN}$).
     3. **`nio_crystal`**: Antiferromagnetic $\text{NiO}$ crystal under volume compression & Coulomb interaction $\text{LSDA}+U$ ($U = 6.0\text{ eV}$, spin collapse at $>70\%$ compression; Thassana & Techitdheera, 2011, *J. Nanosci. Nanotechnol.*, 11(12), 10900–10903; $E = 200.0\text{ MPa}, R = 10\text{ nm}, F = 8.0\text{ nN}$).

---

## Cross-Reference Skills
- For book covers and LaTeX textbook alignment: `rbru-latex-textbook-builder` and `academic-book-cover-architect`.
- For circuit olympiad analysis: `nextgen-physics-virtual-lab-architect`.

