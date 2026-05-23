#!/usr/bin/env python3
"""
Dimension 1: Algebraic Closure - Polynomial roots in the complex plane
Shows how i completes the field: every polynomial has exactly n roots in C.
"""
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Circle
import os

OUTPUT_DIR = os.path.join(os.path.dirname(__file__), '..', 'figures')
os.makedirs(OUTPUT_DIR, exist_ok=True)

# ------------------------------------------------------------
# Example 1: x^2 + 1 = 0 roots at ±i
# ------------------------------------------------------------
fig, axes = plt.subplots(1, 3, figsize=(15, 5))

# Panel 1: Simple quadratic
poly1 = [1, 0, 1]      # x^2 + 1
roots1 = np.roots(poly1)
x = np.linspace(-2, 2, 400)
y = x**2 + 1
ax = axes[0]
ax.plot(x, y, 'b-', linewidth=2, label='f(x) = x² + 1')
ax.axhline(y=0, color='gray', linewidth=0.5)
ax.axvline(x=0, color='gray', linewidth=0.5)
ax.plot([], [], ' ')  # placeholder for legend order
# Mark where it WOULD intersect if it could
ax.set_xlim(-2, 2)
ax.set_ylim(-1, 5)
ax.set_title('Real plane: no intersection with zero', fontsize=11)
ax.set_xlabel('x')
ax.set_ylabel('f(x)')
ax.legend(fontsize=8)
ax.grid(alpha=0.3)
ax.text(0.5, 0.9, 'No real roots:\nx² = -1 has no real solution',
        transform=ax.transAxes, fontsize=9, ha='center',
        bbox=dict(boxstyle='round', facecolor='wheat', alpha=0.8))

# Panel 2: Roots in complex plane
ax = axes[1]
ax.add_patch(Circle((0, 0), 0.05, color='red', alpha=0.3, label='unit circle'))
ax.scatter(roots1.real, roots1.imag, color='red', s=200, zorder=5, marker='x', linewidths=3)
for r in roots1:
    ax.annotate(f'({r.real:.1f}, {r.imag:.1f}i)', (r.real, r.imag),
                xytext=(10, 10), textcoords='offset points', fontsize=9)
ax.axhline(y=0, color='gray', linewidth=0.5)
ax.axvline(x=0, color='gray', linewidth=0.5)
ax.set_xlim(-2, 2)
ax.set_ylim(-2, 2)
ax.set_aspect('equal')
ax.set_title('Complex plane: roots at ±i', fontsize=11)
ax.set_xlabel('Re(z)')
ax.set_ylabel('Im(z)')
ax.grid(alpha=0.3)
ax.text(0.5, 0.9, 'x² + 1 = 0\nx = ±i', transform=ax.transAxes,
        fontsize=10, ha='center', va='top',
        bbox=dict(boxstyle='round', facecolor='lightgreen', alpha=0.8))

# Panel 3: Higher-order polynomials, all roots in complex plane
ax = axes[2]
colors = plt.cm.tab10(np.linspace(0, 1, 5))
orders = [2, 3, 4, 5, 6]
for i, order in enumerate(orders):
    # Random polynomial with integer coefficients (to keep it simple)
    np.random.seed(42 + i)
    coeffs = np.random.randint(-5, 6, order + 1).astype(float)
    coeffs[0] = 1  # leading coefficient = 1 for monic
    r = np.roots(coeffs)
    ax.scatter(r.real, r.imag, color=colors[i], s=30, alpha=0.7,
               label=f'deg={order}', zorder=3)

ax.add_patch(Circle((0, 0), 1, fill=False, color='gray', linestyle='--', linewidth=0.5))
ax.axhline(y=0, color='gray', linewidth=0.5)
ax.axvline(x=0, color='gray', linewidth=0.5)
ax.set_xlim(-3, 3)
ax.set_ylim(-3, 3)
ax.set_aspect('equal')
ax.set_title('Roots of random polynomials in C', fontsize=11)
ax.set_xlabel('Re(z)')
ax.set_ylabel('Im(z)')
ax.legend(fontsize=8, loc='upper right')
ax.grid(alpha=0.3)
ax.text(0.5, 0.05, 'Fundamental Theorem of Algebra:\nevery n-degree polynomial has n roots in C',
        transform=ax.transAxes, fontsize=8, ha='center',
        bbox=dict(boxstyle='round', facecolor='lightyellow', alpha=0.8))

plt.suptitle('Dimension 1: Algebraic Closure — i makes every equation solvable',
             fontsize=13, fontweight='bold')
plt.tight_layout()
plt.savefig(os.path.join(OUTPUT_DIR, 'algebraic_closure.png'), dpi=150)
plt.close()
print(f'Saved figures/algebraic_closure.png')

# ------------------------------------------------------------
# Example 2: Eigenvalues of a real matrix that cross into complex
# ------------------------------------------------------------
fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10, 4))

# Real 2D rotation matrix has complex eigenvalues
theta = np.pi / 4
R = np.array([[np.cos(theta), -np.sin(theta)],
              [np.sin(theta), np.cos(theta)]])
eigvals = np.linalg.eigvals(R)

ax1.scatter(eigvals.real, eigvals.imag, color='red', s=200, marker='x', linewidths=3)
ax1.add_patch(Circle((0, 0), 1, fill=False, color='gray', linestyle='--'))
ax1.axhline(y=0, color='gray', linewidth=0.5)
ax1.axvline(x=0, color='gray', linewidth=0.5)
ax1.set_xlim(-1.5, 1.5)
ax1.set_ylim(-1.5, 1.5)
ax1.set_aspect('equal')
ax1.set_title(f'Rotation by {theta*180/np.pi:.0f}°\neigenvalues: {eigvals[0]:.3f}, {eigvals[1]:.3f}',
              fontsize=10)
ax1.grid(alpha=0.3)

# Trace of eigenvalues as rotation angle varies
angles = np.linspace(0, 2 * np.pi, 100)
eig_real = []
eig_imag = []
for a in angles:
    R = np.array([[np.cos(a), -np.sin(a)],
                  [np.sin(a), np.cos(a)]])
    ev = np.linalg.eigvals(R)
    eig_real.extend(ev.real)
    eig_imag.extend(ev.imag)

ax2.scatter(eig_real, eig_imag, s=1, alpha=0.5, color='blue')
ax2.add_patch(Circle((0, 0), 1, fill=False, color='gray', linestyle='--'))
ax2.axhline(y=0, color='gray', linewidth=0.5)
ax2.axvline(x=0, color='gray', linewidth=0.5)
ax2.set_xlim(-1.5, 1.5)
ax2.set_ylim(-1.5, 1.5)
ax2.set_aspect('equal')
ax2.set_title('Eigenvalue trace: rotation angle θ ∈ [0, 2π]', fontsize=10)
ax2.grid(alpha=0.3)

plt.suptitle('Matrix eigenvalues in C: real matrices can have complex eigenvalues',
             fontsize=11, fontweight='bold')
plt.tight_layout()
plt.savefig(os.path.join(OUTPUT_DIR, 'algebraic_closure_eigenvalues.png'), dpi=150)
plt.close()
print(f'Saved figures/algebraic_closure_eigenvalues.png')
