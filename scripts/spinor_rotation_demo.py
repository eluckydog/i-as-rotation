#!/usr/bin/env python3
"""
Dimension 3: Spinor Rotation — i generates rotations in 2D and SU(2)
Shows how complex multiplication produces rotation and connects to Pauli matrices.
"""
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import os

OUTPUT_DIR = os.path.join(os.path.dirname(__file__), '..', 'figures')
os.makedirs(OUTPUT_DIR, exist_ok=True)

# ------------------------------------------------------------
# Panel 1: Complex multiplication = 2D rotation
# ------------------------------------------------------------
fig, axes = plt.subplots(2, 3, figsize=(14, 9))

# Panel 1: Point rotated by complex multiplication
z_orig = 1 + 0.5j   # initial point
angles_deg = [30, 60, 90, 120, 180]
ax = axes[0, 0]
ax.scatter(z_orig.real, z_orig.imag, color='blue', s=100, zorder=5, label='z₀')
for ang in angles_deg:
    theta = np.radians(ang)
    rot = np.exp(1j * theta)  # e^{i*theta}
    z_rot = z_orig * rot
    ax.scatter(z_rot.real, z_rot.imag, s=30, alpha=0.6, label=f'{ang}°' if ang in [30, 90, 180] else '')
    ax.plot([0, z_rot.real], [0, z_rot.imag], alpha=0.3, linewidth=0.5)

ax.plot([0, z_orig.real], [0, z_orig.imag], 'b-', linewidth=2, alpha=0.7)
# Show rotation arc
theta_arc = np.linspace(0, np.radians(90), 50)
arc_x = np.abs(z_orig) * np.cos(theta_arc)
arc_y = np.abs(z_orig) * np.sin(theta_arc)
ax.plot(arc_x, arc_y, 'r-', linewidth=1, alpha=0.5, label='rotation arc')

# Draw unit circle
circle = plt.Circle((0, 0), np.abs(z_orig), fill=False, color='gray', linestyle='--', linewidth=0.5)
ax.add_patch(circle)
ax.axhline(y=0, color='gray', linewidth=0.5)
ax.axvline(x=0, color='gray', linewidth=0.5)
ax.set_xlim(-2, 2)
ax.set_ylim(-2, 2)
ax.set_aspect('equal')
ax.set_title('z·e^{i\u03b8} = 2D rotation', fontsize=11)
ax.legend(fontsize=8)
ax.grid(alpha=0.3)

# Panel 2: Rotating a whole shape (triangle) with complex multiplication
ax = axes[0, 1]
triangle = np.array([1+0j, 0.5+1j, -0.5+0.5j, 1+0j])  # closed triangle
for ang in [0, 30, 60, 90, 135, 180]:
    theta = np.radians(ang)
    rot_tri = triangle * np.exp(1j * theta)
    alpha = 0.3 + 0.5 * (1 - ang / 180)
    ax.plot(rot_tri.real, rot_tri.imag, '-', alpha=alpha, linewidth=1.5, label=f'{ang}°' if ang in [0, 90, 180] else '')

ax.axhline(y=0, color='gray', linewidth=0.5)
ax.axvline(x=0, color='gray', linewidth=0.5)
ax.set_xlim(-2, 2)
ax.set_ylim(-2, 2)
ax.set_aspect('equal')
ax.set_title('e^{i\u03b8} rotates the whole shape', fontsize=11)
ax.legend(fontsize=8)
ax.grid(alpha=0.3)

# Panel 3: 720° to return to original (spinor property)
ax = axes[0, 2]
angles = np.linspace(0, 720, 200)
spinor = np.exp(1j * np.radians(angles / 2))  # SU(2) rotation: theta/2
regular = np.exp(1j * np.radians(angles))
ax.plot(angles, spinor.real, 'b-', linewidth=1.5, label='SU(2): cos(\u03b8/2)')
ax.plot(angles, regular.real, 'r--', linewidth=1.5, label='SO(2): cos(\u03b8)')
ax.axhline(0, color='gray', linewidth=0.5)
ax.axvline(360, color='orange', linestyle=':', alpha=0.5, label='\u03b8=360°')
ax.axvline(720, color='green', linestyle=':', alpha=0.5, label='\u03b8=720°')
ax.set_xlabel('Rotation angle \u03b8 (degrees)')
ax.set_ylabel('Real part')
ax.set_title('Spinor needs 720° to return (SU(2) vs SO(2))', fontsize=10)
ax.legend(fontsize=7)
ax.grid(alpha=0.3)

# Panel 4: Pauli matrices with i
ax = axes[1, 0]
ax.axis('off')
sigma_y = np.array([[0, -1j], [1j, 0]])
info_text = (
    'Pauli matrices (spin-1/2 generators):\n\n'
    '\u03c3_x = [[0, 1], [1, 0]]\n'
    '\u03c3_y = [[0, \u2212i], [i, 0]]    ← i is HERE\n'
    '\u03c3_z = [[1, 0], [0, \u22121]]\n\n'
    'Without i, \u03c3_y would commute with \u03c3_z.\n'
    'With i, [\u03c3_y, \u03c3_z] = 2i\u03c3_x.\n\n'
    'i = the extra algebraic dimension\n'
    'that makes rotation possible'
)
ax.text(0.05, 0.95, info_text, transform=ax.transAxes, fontsize=10,
        va='top', family='monospace',
        bbox=dict(boxstyle='round', facecolor='lightyellow', alpha=0.9))
ax.set_title('SU(2) spinor rotation generators', fontsize=11)

# Panel 5: Bloch sphere representation
ax = axes[1, 1]
ax.axis('off')
bloch_text = (
    'Bloch sphere: |\u03c8\u27e9 = cos(\u03b8/2)|0\u27e9 + e^{i\u03c6}sin(\u03b8/2)|1\u27e9\n\n'
    'Every qubit state is a point on\n'
    'the sphere, defined by two angles.\n\n'
    'i here:\n'
    '  \u2022 e^{i\u03c6} = relative phase factor\n'
    '  \u2022 i\u03c3_y generates rotation around y-axis\n'
    '  \u2022 Any single-qubit gate = e^{i(\u03b8/2)\u03c3\u00b7n}\n\n'
    'No i → no phase → no quantum gates'
)
ax.text(0.05, 0.95, bloch_text, transform=ax.transAxes, fontsize=10,
        va='top', family='monospace',
        bbox=dict(boxstyle='round', facecolor='lavender', alpha=0.9))
ax.set_title('Bloch sphere & qubit rotations', fontsize=11)

# Panel 6: Rotation matrix from complex multiplication
ax = axes[1, 2]
theta = np.radians(45)
# Complex: z -> e^{i*theta} * z
# In matrix form: [Re; Im] -> [[cos, -sin], [sin, cos]] * [Re; Im]
Rmat = np.array([[np.cos(theta), -np.sin(theta)],
                  [np.sin(theta), np.cos(theta)]])
ax.axis('off')
mat_text = (
    'Complex rotation ↔ matrix rotation:\n\n'
    'e^{i\u03b8}·(a + ib)  ↔  R(\u03b8)·[a; b]\n\n'
    f'For \u03b8 = 45°:\n'
    f'R = [[{Rmat[0,0]:.3f}, {Rmat[0,1]:.3f}],\n'
    f'     [{Rmat[1,0]:.3f}, {Rmat[1,1]:.3f}]]\n\n'
    'i = \u03b5_{jk} = antisymmetric symbol\n'
    'in disguise. That "90° rotation"\n'
    'is the same \u03b5 that defines\n'
    'angular momentum commutation.'
)
ax.text(0.05, 0.95, mat_text, transform=ax.transAxes, fontsize=10,
        va='top', family='monospace',
        bbox=dict(boxstyle='round', facecolor='honeydew', alpha=0.9))
ax.set_title('Complex ↔ Matrix rotation equivalence', fontsize=11)

plt.suptitle('Dimension 3: Spinor Rotation — i generates rotations in physics',
             fontsize=13, fontweight='bold')
plt.tight_layout()
plt.savefig(os.path.join(OUTPUT_DIR, 'spinor_rotation.png'), dpi=150)
plt.close()
print('Saved figures/spinor_rotation.png')
