#!/usr/bin/env python3
"""
Dimension 4: Analytic Signal — i extends real signals to the complex plane
Shows Hilbert transform, analytic signal, and instantaneous frequency extraction.
"""
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from scipy.signal import hilbert
import os

OUTPUT_DIR = os.path.join(os.path.dirname(__file__), '..', 'figures')
os.makedirs(OUTPUT_DIR, exist_ok=True)

# Generate a modulated signal: AM + FM
fs = 1000  # sampling rate
t = np.linspace(0, 2, 2 * fs, endpoint=False)

# Carrier at 50 Hz, modulated in amplitude and frequency
fc = 50
carrier = np.sin(2 * np.pi * fc * t)
# Amplitude modulation (AM)
am = 0.5 * (1 + 0.8 * np.sin(2 * np.pi * 2 * t))  # 2 Hz modulation
# Frequency modulation (FM)
fm_dev = 10  # Hz deviation
fm = np.sin(2 * np.pi * fc * t + fm_dev / 2 * np.sin(2 * np.pi * 3 * t))

x = am * carrier + 0.3 * fm  # mixed signal

# Analytic signal via Hilbert transform
z = hilbert(x)   # z(t) = x(t) + i*H[x(t)]

# Instantaneous attributes
inst_amp = np.abs(z)
inst_phase = np.unwrap(np.angle(z))
inst_freq = np.diff(inst_phase) / (2 * np.pi * (t[1] - t[0]))

fig, axes = plt.subplots(3, 2, figsize=(14, 10))

# Panel 1: Real signal
ax = axes[0, 0]
t_short = t[:500]
ax.plot(t_short, x[:500], 'b-', linewidth=1, label='x(t)')
ax.set_xlabel('Time (s)')
ax.set_ylabel('Amplitude')
ax.set_title('Real signal x(t) — only amplitude, no phase info')
ax.grid(alpha=0.3)
ax.legend(fontsize=8)

# Panel 2: Analytic signal in complex plane (from t=0.5 to t=1.0)
ax = axes[0, 1]
t_range = (t >= 0.5) & (t <= 1.0)
z_sel = z[t_range]
ax.plot(z_sel.real, z_sel.imag, 'b-', linewidth=0.8, alpha=0.7)
# Color gradient by time
for i in range(0, len(z_sel), 20):
    alpha = 0.3 + 0.7 * (i / len(z_sel))
    ax.scatter(z_sel.real[i], z_sel.imag[i], s=10, alpha=alpha, color='red')
ax.axhline(y=0, color='gray', linewidth=0.5)
ax.axvline(x=0, color='gray', linewidth=0.5)
ax.set_aspect('equal')
ax.set_title('Analytic signal: z(t) = x(t) + i\u00b7H[x(t)]\nin complex plane (0.5-1.0s)')
ax.set_xlabel('Re(z)')
ax.set_ylabel('Im(z)')
ax.grid(alpha=0.3)

# Panel 3: Instantaneous amplitude
ax = axes[1, 0]
t_short = t[:800]
ax.plot(t_short, x[:800], 'b-', alpha=0.3, linewidth=0.5, label='x(t)')
ax.plot(t_short, inst_amp[:800], 'r-', linewidth=1.5, label='|z(t)| (instantaneous amp)')
ax.plot(t_short, -inst_amp[:800], 'r-', linewidth=1.5, alpha=0.5)
ax.set_xlabel('Time (s)')
ax.set_ylabel('Amplitude')
ax.set_title('Instantaneous amplitude A(t) = |z(t)|')
ax.legend(fontsize=8)
ax.grid(alpha=0.3)

# Panel 4: Instantaneous phase
ax = axes[1, 1]
ax.plot(t[1:], inst_phase[1:] / (2 * np.pi), 'g-', linewidth=1)
ax.set_xlabel('Time (s)')
ax.set_ylabel('Phase (cycles)')
ax.set_title('Instantaneous phase \u03c6(t) = arg(z(t))')
ax.grid(alpha=0.3)

# Panel 5: Instantaneous frequency
ax = axes[2, 0]
t_freq = t[1:]
ax.plot(t_freq[:1000], inst_freq[:1000], 'purple', linewidth=1.5)
ax.axhline(fc, color='gray', linestyle='--', alpha=0.5, label=f'carrier={fc}Hz')
ax.set_xlabel('Time (s)')
ax.set_ylabel('Frequency (Hz)')
ax.set_title('Instantaneous frequency f(t) = d\u03c6/dt / 2\u03c0')
ax.legend(fontsize=8)
ax.grid(alpha=0.3)
ax.set_ylim(30, 80)

# Panel 6: Comparison with raw spectrum
ax = axes[2, 1]
freq_axis = np.fft.rfftfreq(len(x), 1/fs)
X = np.fft.rfft(x)
ax.plot(freq_axis[:200], np.abs(X[:200]), 'b-', linewidth=1, label='|X(f)| (FFT)')
ax.set_xlabel('Frequency (Hz)')
ax.set_ylabel('Magnitude')
ax.set_title('Fourier spectrum — reference')
ax.grid(alpha=0.3)
ax.legend(fontsize=8)
ax.set_xlim(0, 100)

plt.suptitle('Dimension 4: Analytic Signal — i extends real signals to complex plane\n'
             'z(t) = x(t) + i\u00b7H[x(t)] unlocks amplitude, phase & frequency simultaneously',
             fontsize=12, fontweight='bold')
plt.tight_layout()
plt.savefig(os.path.join(OUTPUT_DIR, 'analytic_signal.png'), dpi=150)
plt.close()
print('Saved figures/analytic_signal.png')
