---
name: i-as-rotation
description: "Imaginary unit i cross-domain analysis (5 dimensions). Trigger: i cross-domain explanation, complex numbers essence, AC circuit phase, spinor rotation, Hilbert transform, analytic signal, complex potential, conformal mapping, why i appears in physics, i squared, Euler formula i role. Also: user wants to understand i across domains or run 5-dimension demo."
license: MIT
version: 1.0.0
---

# i: The Generator of Rotation — Five Faces of the Imaginary Unit

## Core Insight

**i² = −1**

This is an **algebraic instruction**: multiply by i means rotate 90° counterclockwise. A complex number z = a + bi is simultaneously a number and a **rotation-plus-scaling operation**.

| Dimension | Physical System | Core Formula | i's Role | Deviation Signal |
|-----------|----------------|-------------|----------|-----------------|
| Algebraic Closure | Equation solving, eigenvalues | x² + 1 = 0 → x = ±i | Makes every polynomial solvable | Real field not closed |
| Phase Shifter | AC circuits, impedance | V = I·(R + iX) | i separates real/reactive power | Harmonic distortion |
| Spinor Rotation | Quantum spin, SU(2) | e^{iθσ/2} | i generates rotation algebra | Decoherence |
| Analytic Signal | Communication, radar | z(t) = x + i·Ĥ[x] | i extends real signal to complex plane | Instantaneous freq anomalies |
| Complex Potential | Fluids, EM | w(z) = φ + iψ | i conjugates potential with stream function | Singularities, vortices |

## Structure

```
i-as-rotation/
├── SKILL.md
├── references/ (5 dimension docs)
└── scripts/ (5 runnable demos + figures/)
```

## How to Use

### Cross-Domain Explanation
- User asks why i appears in domain X → match to the table above
- For deep dive → read `references/` file for that dimension
- Project repo at `projects/i-as-rotation/` has full docs, experiments, and figures

### Run Demo
```powershell
$env:PYTHONIOENCODING="utf-8"
python scripts/phase_shifter_demo.py
```

### Analyze System
- **Polynomial has no real root?** → i is needed (algebraic closure)
- **AC circuit with phase shift?** → i separates R from X (phase shifter)
- **Quantum spin/rotation?** → i in Pauli matrices (spinor rotation)
- **Real signal needs phase info?** → i in Hilbert transform (analytic signal)
- **2D potential flow?** → i conjugates φ and ψ (complex potential)

## Working Directory

Project: `projects/i-as-rotation/`
Skill: `~/.qclaw/skills/i-growth-constant/` (scripts + references synced from project)

## Limitations

- All demos assume ideal conditions (linear circuits, inviscid flow, stationary signals)
- Phase analysis requires sinusoidal steady-state assumption
- Spinor visualization is simplified to 2D; real SU(2) needs 3D+ representation
- Analytic signal demo uses scipy.signal.hilbert (requires SciPy)
- Not intended for production circuit/flow design
