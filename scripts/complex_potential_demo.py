#!/usr/bin/env python3
"""
Dimension 5: Complex Potential — i unifies fluid dynamics and electromagnetism
Shows how w(z) = phi + i*psi describes 2D potential flows.
"""
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import os

OUTPUT_DIR = os.path.join(os.path.dirname(__file__), '..', 'figures')
os.makedirs(OUTPUT_DIR, exist_ok=True)

# Create a grid in the complex plane
nx, ny = 100, 100
x = np.linspace(-3, 3, nx)
y = np.linspace(-3, 3, ny)
X, Y = np.meshgrid(x, y)
Z = X + 1j * Y

# ------------------------------------------------------------
# Flow types
# ------------------------------------------------------------

# 1. Uniform flow: w(z) = U*z (U = velocity)
def uniform_flow(z, U=1.0):
    return U * z

# 2. Source/sink: w(z) = m/(2*pi) * log(z)
def source_flow(z, m=1.0):
    return m / (2 * np.pi) * np.log(z)

# 3. Vortex: w(z) = -i*Gamma/(2*pi) * log(z)
def vortex_flow(z, Gamma=1.0):
    return -1j * Gamma / (2 * np.pi) * np.log(z)

# 4. Doublet: w(z) = mu / (2*pi) / z
def doublet_flow(z, mu=1.0):
    return mu / (2 * np.pi) / z

# 5. Joukowski airfoil transformation: zeta = z + 1/z
def joukowski(z):
    return z + 1.0 / z

fig, axes = plt.subplots(2, 3, figsize=(15, 10))

flows = [
    ('Uniform flow\nw(z) = Uz', uniform_flow(Z), [0, 1, 2]),
    ('Source flow\nw(z) = m/2\u03c0 · log(z)', source_flow(Z), [2]),
    ('Vortex flow\nw(z) = \u2212i\u0393/2\u03c0 · log(z)', vortex_flow(Z), [2]),
    ('Doublet flow\nw(z) = \u03bc/2\u03c0 · 1/z', doublet_flow(Z), [2]),
    ('Joukowski map\n\u03b6 = z + 1/z', joukowski(Z), [4]),
]

for idx, (title, w, skip_patterns) in enumerate(flows):
    ax = axes[idx // 3, idx % 3]
    
    phi = np.real(w)   # potential (equipotential lines)
    psi = np.imag(w)   # stream function (streamlines)
    
    # Streamlines (contours of constant psi)
    levels_s = np.linspace(np.nanmin(psi), np.nanmax(psi), 15)
    cs_s = ax.contour(X, Y, psi, levels=levels_s, colors='blue', linewidths=0.8, alpha=0.6)
    
    # Equipotential lines (contours of constant phi)
    levels_p = np.linspace(np.nanmin(phi), np.nanmax(phi), 15)
    cs_p = ax.contour(X, Y, phi, levels=levels_p, colors='red', linewidths=0.8, alpha=0.4, linestyles='--')
    
    ax.set_xlim(-3, 3)
    ax.set_ylim(-3, 3)
    ax.set_aspect('equal')
    ax.set_title(title, fontsize=10)
    ax.set_xlabel('Re(z)')
    ax.set_ylabel('Im(z)')
    
    # Add legend for the last non-empty panel
    if idx == 0:
        # Only create legend items once
        from matplotlib.lines import Line2D
        legend_elements = [Line2D([0], [0], color='blue', lw=1, label='Streamlines (\u03c8)'),
                           Line2D([0], [0], color='red', lw=1, linestyle='--', label='Equipotentials (\u03c6)')]
        ax.legend(handles=legend_elements, fontsize=7, loc='upper right')

# Panel 6: Summary of the flow-potential relationship
ax = axes[1, 2]
ax.axis('off')
summary = (
    'Complex potential: w(z) = \u03c6 + i\u03c8\n\n'
    'Cauchy-Riemann:\n'
    '  \u2202\u03c6/\u2202x = \u2202\u03c8/\u2202y\n'
    '  \u2202\u03c6/\u2202y = \u2212\u2202\u03c8/\u2202x\n\n'
    'Velocity field V = (dw/dz)*\n\n'
    'Blue = streamlines (\u03c8 = const):\n'
    '  Fluid flows along these lines\n\n'
    'Red = equipotentials (\u03c6 = const):\n'
    '  Lines of constant potential\n\n'
    'Blue \u22a5 Red everywhere!\n'
    '(by Cauchy-Riemann)\n\n'
    'i makes \u03c6 and \u03c8 conjugate\n'
    'harmonic functions.'
)
ax.text(0.05, 0.95, summary, transform=ax.transAxes, fontsize=9,
        va='top', family='monospace',
        bbox=dict(boxstyle='round', facecolor='honeydew', alpha=0.9))

plt.suptitle('Dimension 5: Complex Potential — i unifies flow and potential\n'
             'w(z) = \u03c6(x,y) + i\u03c8(x,y): one complex function, two orthogonal fields',
             fontsize=12, fontweight='bold')
plt.tight_layout()
plt.savefig(os.path.join(OUTPUT_DIR, 'complex_potential.png'), dpi=150)
plt.close()
print('Saved figures/complex_potential.png')

# ------------------------------------------------------------
# Extra: Joukowski airfoil
# ------------------------------------------------------------
fig, ax = plt.subplots(1, 1, figsize=(6, 6))

# Circle in z-plane (center slightly offset for asymmetric airfoil)
theta_c = np.linspace(0, 2*np.pi, 200)
r_c = 1.1
cx, cy = -0.1, 0.1  # center offset
z_circle = (cx + 1j*cy) + r_c * np.exp(1j * theta_c)

# Apply Joukowski transform
zeta = z_circle + 1.0 / z_circle

# Plot both
ax.plot(z_circle.real, z_circle.imag, 'b-', linewidth=1.5, alpha=0.5, label='Circle in z-plane')
ax.plot(zeta.real, zeta.imag, 'r-', linewidth=2, label='Airfoil in \u03b6-plane')
ax.axhline(y=0, color='gray', linewidth=0.5)
ax.axvline(x=0, color='gray', linewidth=0.5)
ax.set_xlim(-3, 3)
ax.set_ylim(-1.5, 1.5)
ax.set_aspect('equal')
ax.set_title('Joukowski transform: circle \u2192 airfoil\n\u03b6 = z + 1/z', fontsize=12)
ax.set_xlabel('Re(\u03b6)')
ax.set_ylabel('Im(\u03b6)')
ax.legend(fontsize=9)
ax.grid(alpha=0.3)

plt.tight_layout()
plt.savefig(os.path.join(OUTPUT_DIR, 'complex_potential_joukowski.png'), dpi=150)
plt.close()
print('Saved figures/complex_potential_joukowski.png')
