"""Render the triangular layers of a tetrahedral gift count for n days.

Each dot stands for one gift. For day d there are C(d+1,2) dots,
so all n layers contain C(n+2,3) dots.
"""
from __future__ import annotations

import argparse
from math import ceil, comb, sqrt
from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

CREAM = "#fcfbf7"
INK = "#243830"
MUTED = "#53635a"
GREEN = "#426c62"

def render(n: int, output: Path) -> None:
    cols = min(n, 4)
    rows = ceil(n / cols)
    cell = max(2.15, n * .145)
    width = max(8.5, cols * cell + .75)
    height = 2.0 + rows * cell
    fig, axes = plt.subplots(rows, cols, squeeze=False, figsize=(width,height),
                             facecolor=CREAM)
    fig.subplots_adjust(left=.055, right=.945, bottom=.85/height,
                        top=1-1.2/height, wspace=.18, hspace=.22)
    fig.text(.055, 1-.30/height, "The triangular layers of a tetrahedron",
             color=INK, fontsize=20, fontweight="bold", va="top")
    fig.text(.055, 1-.72/height,
             f"One dot per gift; each triangle is the delivery on one day of a {n}-day Christmas.",
             color=MUTED, fontsize=11.5, va="top")
    total = 0
    for d, ax in enumerate(axes.flat, 1):
        ax.set_axis_off()
        if d > n:
            continue
        x, y = [], []
        for row in range(d):
            for j in range(row + 1):
                x.append(j-row/2)
                y.append(-row*sqrt(3)/2+(d-1)*sqrt(3)/4)
        count = len(x)
        assert count == comb(d+1, 2)
        total += count
        ax.scatter(x,y,s=min(65, (cell*54/max(n,1))**2),color=GREEN,
                   edgecolors="none")
        ax.set_aspect("equal")
        ax.set_xlim(-max(n/2,.8),max(n/2,.8))
        ax.set_ylim(-max(n*sqrt(3)/4,.8),max(n*sqrt(3)/4,.8))
        ax.set_title(f"Day {d}: {count:,}",fontsize=11.5,color=INK,
                     pad=2,fontweight="semibold")
    assert total == comb(n+2,3)
    fig.text(.055,.31/height,
             rf"$\sum_{{d=1}}^{{{n}}}\binom{{d+1}}{{2}}=\binom{{{n}+2}}{{3}}={total:,}$",
             fontsize=17, fontweight="bold",color=INK,va="bottom")
    output.parent.mkdir(parents=True,exist_ok=True)
    dpi = max(1,min(200,int(sqrt(40_000_000/(width*height)))))
    fig.savefig(output,dpi=dpi,facecolor=CREAM)
    plt.close(fig)

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--days",type=int,default=12)
    parser.add_argument("--output",type=Path,default=Path(__file__).resolve().parents[1]/"figures"/"christmas_tetrahedral.png")
    args = parser.parse_args()
    if args.days < 1:
        parser.error("--days must be positive")
    render(args.days,args.output)
