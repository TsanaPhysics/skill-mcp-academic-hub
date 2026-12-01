# Energy Stores & Transfer Pathways Technical Specification

Specification aligned with Every Joule (Techartist), Cambridge IGCSE 0625, and AQA GCSE 8463.

## 1. Physical Formulas & Constants

- Acceleration due to gravity: $g = 9.81 \text{ m/s}^2$ (standard) or $9.80 \text{ m/s}^2$ (AQA)
- Kinetic Energy:
  $$E_k = \frac{1}{2} m v^2$$
- Gravitational Potential Energy:
  $$E_p = m g h$$
- Elastic Potential Energy:
  $$E_e = \frac{1}{2} k e^2 \quad (\text{within limit of proportionality})$$
- Specific Heat Capacity:
  $$\Delta E = m c \Delta\theta$$
- Power:
  $$P = \frac{W}{t} = \frac{\Delta E}{t}$$
- Efficiency:
  $$\eta = \frac{\text{Useful Energy Output}}{\text{Total Energy Input}} \times 100\%$$

## 2. The 8 Energy Stores (Color Codes & Particle Shader Attributes)

1. **Kinetic Store** (`#2f7bff` | RGB: `47, 123, 255`)
2. **Gravitational Store** (`#8a4dff` | RGB: `138, 77, 255`)
3. **Elastic Store** (`#ff3fb4` | RGB: `255, 63, 180`)
4. **Thermal Store** (`#ff7a1c` | RGB: `255, 122, 28`)
5. **Chemical Store** (`#26c75a` | RGB: `38, 199, 90`)
6. **Nuclear Store** (`#e8233a` | RGB: `232, 35, 58`)
7. **Electrostatic Store** (`#18c4dc` | RGB: `24, 196, 220`)
8. **Magnetic Store** (`#ffcf1a` | RGB: `255, 207, 26`)

## 3. The 4 Transfer Pathways

- **Mechanical Working**: Forces acting over distance ($\vec{F} \cdot \vec{s}$).
- **Electrical Working**: Charges moving through potential differences ($I \cdot V \cdot t$).
- **Heating**: Temperature gradient conduction, convection.
- **Radiation**: Electromagnetic radiation (photons, infrared, light).

