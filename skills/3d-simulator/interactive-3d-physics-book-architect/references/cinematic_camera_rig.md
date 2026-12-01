# Cinematic Documentary Camera Rig Specification

Technical guide for implementing film-style camera systems in Three.js for interactive academic books.

## 1. Camera Math & Smooth Transitions

To avoid sudden jumps between director cuts, use vector linear interpolation (`lerp`):

```javascript
// Frame update loop
currentCamPos.lerp(targetCamPos, lerpSpeed); // e.g. 0.045 to 0.08
currentLookAt.lerp(targetLookAt, lerpSpeed);
camera.position.copy(currentCamPos);
camera.lookAt(currentLookAt);
```

## 2. Director Shot Presets for Academic Demos

1. **Wide Establishing Shot**:
   - `targetLookAt`: `(0, 0.4, 0)`
   - `targetCamPos`: Orbit at radius `7.5` to `8.5`, elevation `4.0`
   - Purpose: Orients the reader with the open book layout.
2. **Low-Angle Tracking (Dolly Shot)**:
   - Tracks target object position with damping:
   - `targetLookAt`: `(targetObj.x, targetObj.y + 0.2, targetObj.z)`
   - `targetCamPos`: `(targetObj.x * 0.6, 1.4, 4.2)`
3. **Macro Focus Shot**:
   - Zooms into meters, sensors, or glowing jars at close range (distance ~ 3.5).
4. **Drone Flyover (360° Arc)**:
   - Continuous angle increment: `angle += speed * dt`
   - Radius ~ 7.0 to 8.0, elevation sinusoidal oscillation.

## 3. Crane & Pan Rig Controls

- Horizontal Pan vector: $\vec{v}_{\text{pan}} = \text{cross}(\vec{v}_{\text{forward}}, \vec{v}_{\text{up}})$
- Vertical Crane vector: $(0, 1, 0)$
- Dolly vector: $\vec{v}_{\text{dolly}} = \vec{v}_{\text{forward}} \cdot \Delta d$

