from pathlib import Path
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch

OUT = Path(__file__).parent
NAVY = '#17324D'
BLUE = '#277DA1'
TEAL = '#2A9D8F'
ORANGE = '#D97721'
PALE_BLUE = '#EAF2F8'
PALE_TEAL = '#E7F4F1'
PALE_ORANGE = '#FCEFE5'
GRAY = '#536273'
LIGHT = '#CBD5DF'

fig, ax = plt.subplots(figsize=(10.8, 4.8))
fig.patch.set_facecolor('white')
ax.set_facecolor('white')
ax.set_xlim(0, 16)
ax.set_ylim(0, 7.1)
ax.axis('off')


def box(x, y, w, h, title, subtitle='', edge=NAVY, face='white', title_size=16, sub_size=13):
    patch = FancyBboxPatch((x, y), w, h, boxstyle='round,pad=0.08,rounding_size=0.12',
                           linewidth=1.8, edgecolor=edge, facecolor=face)
    ax.add_patch(patch)
    if subtitle:
        ax.text(x+w/2, y+h*0.65, title, ha='center', va='center', color=NAVY,
                fontsize=title_size, fontweight='bold', linespacing=1.05)
        ax.text(x+w/2, y+h*0.27, subtitle, ha='center', va='center', color=GRAY,
                fontsize=sub_size, linespacing=1.1)
    else:
        ax.text(x+w/2, y+h/2, title, ha='center', va='center', color=NAVY,
                fontsize=title_size, fontweight='bold', linespacing=1.05)
    return patch


def arrow(start, end, color=GRAY, lw=2.0, style='-|>', connection='arc3,rad=0'):
    ax.add_patch(FancyArrowPatch(start, end, arrowstyle=style, mutation_scale=17,
                                 linewidth=lw, color=color,
                                 connectionstyle=connection, shrinkA=2, shrinkB=2))

ax.text(8, 6.82, 'ONE SELECTED FBA MAP, TWO DISTINCT SUMMARIES',
        ha='center', va='center', fontsize=20, color=NAVY, fontweight='bold')

# Shared object
box(0.3, 2.75, 2.35, 1.75, 'Selected flux\nmap', r'$v^*(\theta)$',
    edge=NAVY, face=PALE_BLUE, title_size=14.0, sub_size=17)
ax.text(1.48, 2.43, 'parametric FBA', ha='center', va='center', fontsize=11.5, color=GRAY)

# Full-space branch
ax.text(3.0, 6.25, 'A. FULL PARAMETER SPACE', ha='left', va='center',
        fontsize=15.5, color=BLUE, fontweight='bold')
box(3.0, 4.75, 3.4, 1.2, 'Full domain', r'$\theta\in\Theta$',
    edge=BLUE, face=PALE_BLUE, title_size=15.0, sub_size=12.8)
box(6.85, 4.75, 4.25, 1.2, 'Ambient Hessian', r'$D^2v^*(\theta)$: facet measure',
    edge=BLUE, face='white', title_size=15.0, sub_size=12.5)
ax.text(8.98, 4.39, 'whole-domain object; continuity required',
        ha='center', va='center', fontsize=12.1, color=GRAY)
arrow((2.65, 4.22), (3.0, 5.78), color=BLUE, connection='angle3,angleA=0,angleB=90')
arrow((6.4, 5.35), (6.85, 5.35), color=BLUE)

# Separation between the mathematical whole-domain object and path statistic
ax.plot([3.0, 11.1], [3.88, 3.88], color=LIGHT, lw=1.1, ls=(0, (4, 4)))
ax.text(7.05, 3.87, 'same map, different summaries — no identification assumed',
        ha='center', va='center', fontsize=11.7, color=GRAY,
        bbox=dict(facecolor='white', edgecolor='none', pad=2.4))

# Pathwise empirical branch
ax.text(3.0, 3.35, 'B. ONE PRESPECIFIED PATH', ha='left', va='center',
        fontsize=15.5, color=TEAL, fontweight='bold')
xs = [3.0, 5.48, 7.96, 10.44, 12.92]
ws = [2.18, 2.18, 2.18, 2.18, 2.58]
y, h = 1.28, 1.55
items = [
    ('Prescribe\npath', r'$\theta(t)$', TEAL, PALE_TEAL, 13.5, 15),
    ('Sample\nfluxes', r'$v^*(\theta(t))$', TEAL, 'white', 13.5, 13.5),
    ('Slope-change\nscore', 'peak per reaction', TEAL, 'white', 12.9, 11.3),
    ('GPR\naggregation', r'$\kappa^\mu(g)$', TEAL, PALE_TEAL, 13.5, 14),
    ('Transcript\ncomparison', 'association only', ORANGE, PALE_ORANGE, 13.3, 11.5),
]
for x, w, (title, sub, edge, face, ts, ss) in zip(xs, ws, items):
    box(x, y, w, h, title, sub, edge=edge, face=face, title_size=ts, sub_size=ss)
# Branch from common map into path, and sequential computation / comparison arrows
arrow((2.65, 3.0), (3.0, 2.08), color=TEAL, connection='arc3,rad=0.08')
for i in range(4):
    arrow((xs[i]+ws[i], y+h/2), (xs[i+1], y+h/2),
          color=ORANGE if i == 3 else TEAL,
          style='<->' if i == 3 else '-|>')

ax.text(8.0, 0.62,
        'The score depends on path, sampling resolution, and selection rule; it is not a full-space curvature estimate.',
        ha='center', va='center', fontsize=12.2, color=NAVY)
fig.subplots_adjust(left=0.015, right=0.985, top=0.98, bottom=0.04)
fig.savefig(OUT/'conceptual_map.pdf', bbox_inches='tight')
fig.savefig(OUT/'conceptual_map.png', dpi=180, bbox_inches='tight')
print('wrote', OUT/'conceptual_map.pdf')
