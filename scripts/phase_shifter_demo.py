#!/usr/bin/env python3
"""
Dimension 2: Phase Shifter - Complex impedance in AC circuits
Shows how i separates real (resistive) and reactive (capacitive/inductive) power.
"""
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import os

OUTPUT_DIR = os.path.join(os.path.dirname(__file__), '..', 'figures')
os.makedirs(OUTPUT_DIR, exist_ok=True)

# RC series circuit: Z = R + 1/(i*omega*C) = R - i/(omega*C)
R = 100.0       # ohms
C = 1e-6        # farad
freqs = np.logspace(1, 5, 200)  # 10 Hz to 100 kHz
omega = 2 * np.pi * freqs

# Complex impedance
Z = R + 1.0 / (1j * omega * C)  # Z = R - i/(omega*C)
Z_mag = np.abs(Z)
Z_phase = np.angle(Z, deg=True)  # phase in degrees (negative = current leads voltage)

fig, axes = plt.subplots(2, 2, figsize=(12, 8))

# Panel 1: Impedance magnitude vs frequency
ax = axes[0, 0]
ax.loglog(freqs, Z_mag, 'b-', linewidth=2)
ax.axhline(R, color='gray', linestyle='--', alpha=0.5, label=f'R = {R}\u03a9 (DC limit)')
ax.set_xlabel('Frequency (Hz)')
ax.set_ylabel('|Z| (\u03a9)')
ax.set_title('Impedance magnitude |Z| = \u221a(R\u00b2 + 1/(\u03c9C)\u00b2)')
ax.grid(True, alpha=0.3)
ax.legend(fontsize=9)
ax.text(0.05, 0.95, f'R={R}\u03a9, C={C*1e6:.0f}\u03bcF',
        transform=ax.transAxes, fontsize=9, va='top',
        bbox=dict(boxstyle='round', facecolor='wheat', alpha=0.8))

# Panel 2: Phase shift vs frequency
ax = axes[0, 1]
ax.semilogx(freqs, Z_phase, 'r-', linewidth=2)
ax.axhline(0, color='gray', linestyle='--', alpha=0.5)
ax.axhline(-45, color='orange', linestyle=':', alpha=0.5, label='\u221245\u00b0 (corner)')
f_c = 1 / (2 * np.pi * R * C)
ax.axvline(f_c, color='orange', linestyle=':', alpha=0.5)
ax.set_xlabel('Frequency (Hz)')
ax.set_ylabel('Phase (degrees)')
ax.set_title('Phase shift \u2220Z = \u2212arctan(1/(\u03c9RC))')
ax.grid(True, alpha=0.3)
ax.legend(fontsize=9)
ax.text(f_c, 10, f'  f_c={f_c:.0f}Hz', fontsize=8, color='orange')

# Panel 3: V/I waveforms at 2 frequencies
for idx, (f_label, f_val, color) in enumerate([('Low f << f_c', f_c/10, 'green'),
                                                 ('High f >> f_c', f_c*10, 'purple')]):
    ax = axes[1, idx]
    t = np.linspace(0, 3/f_val, 300)
    V = np.sin(2 * np.pi * f_val * t)  # assume V=1
    phi = -np.arctan2(1, 2 * np.pi * f_val * R * C)
    I = np.sin(2 * np.pi * f_val * t - phi)
    I = I / np.max(np.abs(I))  # normalize for visual comparison
    ax.plot(t, V, 'b-', linewidth=1.5, label='V(t)')
    ax.plot(t, I, 'r-', linewidth=1.5, label='I(t)')
    ax.axhline(0, color='gray', linewidth=0.5)
    ax.set_title(f'{f_label}\n(\u2206\u03c6={np.degrees(phi):.1f}\u00b0)', fontsize=10)
    ax.set_xlabel('Time (s)')
    ax.set_ylabel('Amplitude')
    ax.legend(fontsize=8)
    ax.grid(alpha=0.3)

plt.suptitle('Dimension 2: Phase Shifter — i separates real and reactive power in AC circuits',
             fontsize=13, fontweight='bold')
plt.tight_layout()
plt.savefig(os.path.join(OUTPUT_DIR, 'phase_shifter.png'), dpi=150)
plt.close()
print('Saved figures/phase_shifter.png')

# Extra: Impedance locus in complex plane (Nyquist plot)
fig, ax = plt.subplots(1, 1, figsize=(6, 6))
# vary omega from 0 to infinity
# Z(omega) = R - i/(omega*C) => Re = R, Im = -1/(omega*C)
# as omega increases, Im goes from -inf to 0
omega_sweep = np.logspace(-2, 6, 500)
Z_sweep = R + 1.0 / (1j * 2 * np.pi * omega_sweep * C)
ax.plot(Z_sweep.real, Z_sweep.imag, 'b-', linewidth=2, label='Z(\u03c9) locus')
ax.scatter([R], [0], color='red', s=100, zorder=5, label=f'DC limit (R={R})')
ax.axhline(0, color='gray', linewidth=0.5)
ax.axvline(0, color='gray', linewidth=0.5)
ax.set_xlabel('Re(Z) (\u03a9)')
ax.set_ylabel('Im(Z) (\u03a9)')
ax.set_title('Complex plane: impedance locus\nZ = R \u2212 i/(\u03c9C)')
ax.set_aspect('equal')
ax.grid(alpha=0.3)
ax.legend(fontsize=9)
# Annotate direction
ax.annotate('\u03c9 \u2192 \u221e', xy=(R, 0), xytext=(R+20, -20),
            arrowprops=dict(arrowstyle='->'), fontsize=9)
ax.annotate('\u03c9 \u2192 0', xy=(0, -200), xytext=(30, -150),
            arrowprops=dict(arrowstyle='->'), fontsize=9)

plt.savefig(os.path.join(OUTPUT_DIR, 'phase_shifter_nyquist.png'), dpi=150)
plt.close()
print('Saved figures/phase_shifter_nyquist.png')
