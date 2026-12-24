"""Two figures accompanying the Twelve Days of Christmas essay.

G(n,k) = C(n+k-1,k) for n >= 1, k >= 0.
The constant sequence counts the holiday's entire gift as one package, even
while it unfolds; the remaining sequences count gifts cumulatively by day.

Mathematical inspiration:
- John D. Cook, "Twelve Days of Christmas and tetrahedral numbers" (2009),
  including Nemo's May 11, 2010 comment about Pascal's triangle and k=0:
  https://www.johndcook.com/blog/2009/12/08/tetrahedral-numbers/
- Dr. Drang, "The tetrahedral days of Christmas" (2024):
  https://leancrew.com/all-this/2024/11/the-tetrahedral-days-of-christmas/
No external data or graphics are used. Only matplotlib is required.

Use --days N --max-degree K for any positive N and nonnegative K.
For large triangles, --format svg or --format pdf preserves scalability.
"""
from __future__ import annotations

import argparse
import csv
from math import comb, sqrt
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch

ROOT = Path(__file__).resolve().parents[1]
INK = "#243830"
MUTED = "#53635a"
COLORS = ["#8c433e", "#426c62", "#ad752e", "#22584d"]
BLUE = "#e0eee9"
GOLD = "#f3e5c8"
BORDER = "#bccbc2"
CREAM = "#fcfbf7"

def gifts(n: int, k: int) -> int:
    if n < 1 or k < 0:
        raise ValueError("n must be positive and k must be nonnegative")
    return comb(n + k - 1, k)

def save_figure(fig, path: Path) -> None:
    # Bound raster memory for large diagrams; SVG/PDF retain scalable text.
    width, height = fig.get_size_inches()
    dpi = max(1, min(200, int(sqrt(40_000_000 / (width * height)))))
    fig.savefig(path, dpi=dpi, facecolor=CREAM)
    plt.close(fig)

def plot_four(n: int, path: Path) -> None:
    """Cumulative counts, one row per day, for the four literal readings."""
    headers = [
        ("One grand\ngift", "Constant"),
        ("One gift\nper day", "Natural"),
        ("Only the\nnew gifts", "Triangular"),
        ("Every gift,\nevery time", "Tetrahedral"),
    ]
    width = max(8.9, 2.15 + .46 * len(f"{gifts(n,3):,}"))
    height = max(3.0, 2.45 + .355*n)
    fig, ax = plt.subplots(figsize=(width,height),facecolor=CREAM)
    ax.set_facecolor(CREAM)
    ax.set_axis_off()
    title = ("Four readings of the Twelve Days of Christmas" if n == 12
             else f"Four readings of a {n}-day Christmas")
    fig.text(.49/width,1-.30/height,title,
             fontsize=19.5,fontweight="bold",color=INK,va="top")
    fig.text(.49/width,1-.70/height,"Total gifts through each day",
             fontsize=12,color=MUTED,va="top")
    ax.set_position([.49/width,.43/height,1-.98/width,1-1.50/height])
    # The first column is narrower; the four interpretations have equal width.
    edges=[0,.13,.3475,.565,.7825,1]
    centers=[(l+r)/2 for l,r in zip(edges,edges[1:])]
    ax.set_xlim(0,1)
    ax.set_ylim(-.7,n+1.65)
    ax.text(centers[0],n+.68,"Day",fontsize=12.5,fontweight="bold",
            color=INK,ha="center",va="center")
    for k,(heading,sequence) in enumerate(headers):
        ax.text(centers[k+1],n+.94,heading,fontsize=12,
                fontweight="bold",ha="center",va="center",color=COLORS[k],
                linespacing=1.08)
        ax.text(centers[k+1],n+.04,sequence,fontsize=9.5,
                color=MUTED,ha="center",va="center")
    ax.hlines(n-.32,0,1,color=INK,linewidth=1.1)
    for d in range(1,n+1):
        y=n-d
        if d==n:
            ax.axhspan(y-.47,y+.47,facecolor=BLUE,zorder=0)
        else:
            ax.hlines(y-.47,0,1,color=BORDER,linewidth=.55,alpha=.6)
        weight="bold" if d==n else "normal"
        ax.text(centers[0],y,f"{d}",ha="center",va="center",
                fontsize=12,color=INK,fontweight=weight)
        for k in range(4):
            ax.text(centers[k+1],y,f"{gifts(d,k):,}",ha="center",va="center",
                    fontsize=12,color=INK,fontweight=weight)
    ax.hlines(-.47,0,1,color=INK,linewidth=1.1)
    save_figure(fig,path)

def plot_pascal(n: int, max_degree: int, path: Path) -> None:
    """Left-aligned Pascal triangle; highlight columns through day n."""
    last_row = n + max_degree - 1
    # Column width grows with digit count rather than shrinking the numbers.
    # Row height stays constant. This avoids assuming a particular n or k.
    rows = last_row + 1
    max_digits = len(str(comb(last_row,last_row//2)))
    cell_width = max(.60, .13 + .106*max_digits)
    width = max(10.8, 1.10 + cell_width*(rows+.48))
    height = max(4.2, 3.1 + .51*rows)
    fig, ax = plt.subplots(figsize=(width,height),facecolor=CREAM)
    ax.set_facecolor(CREAM)

    fig.text(.58/width,1-.32/height,"The mathematics of true love",fontsize=23,
             fontweight="bold",color=INK,va="top")
    fig.text(.58/width,1-.90/height,
             r"Each column is a degree of true love:  $G(n,k)=\binom{n+k-1}{k}$",
             fontsize=13,color=MUTED,va="top")

    # Fixed-size legend elements maintain legibility at any diagram size.
    legend_y=1-1.49/height
    def key(x_inches, face, edge, label):
        x=x_inches/width
        box_width=.23/width
        box_height=.21/height
        fig.add_artist(FancyBboxPatch((x,legend_y-box_height/2),box_width,box_height,
                       boxstyle="round,pad=0,rounding_size=0.004",
                       transform=fig.transFigure,facecolor=face,edgecolor=edge,lw=1.5))
        fig.text(x+.32/width,legend_y,label,fontsize=10.2,color=INK,va="center")
    literal_label=(f"Literal readings ($k=0$–{min(3,max_degree)})"
                   if max_degree else "Literal reading ($k=0$)")
    key(.60,BLUE,"none",literal_label)
    if max_degree>=4:
        extended_label=(f"Generalizations ($k=4$–{max_degree})" if max_degree>4
                        else "Generalization ($k=4$)")
        key(3.88,GOLD,"none",extended_label)
    key(7.47 if max_degree>=4 else 3.88,CREAM,INK,r"$n$-day totals")

    # The outlined cells always terminate the n-day sequence in each column.
    # A small caption records the chosen n and maximum degree, not a special
    # rule for twelve-day Christmases.
    fig.text(.58/width,1-1.90/height,
             rf"Illustrated for $n={n}$ and $k=0,\ldots,{max_degree}$" if max_degree else rf"Illustrated for $n={n}$ and $k=0$",
             fontsize=10,color=MUTED,va="top")

    axis_width = min(width-1.04, max(.88,cell_width)*(rows+.48))
    ax.set_position([.52/width,.78/height,axis_width/width,1-3.05/height])
    ax.set_axis_off()
    fontsize=12
    for k in range(max_degree+1):
        ax.text(k,.85,f"k={k}",ha="center",va="center",fontsize=10,color=MUTED)
    for r in range(last_row+1):
        for k in range(r+1):
            day=r-k+1
            value=comb(r,k)
            x=k
            y=-r
            highlighted=(k<=max_degree and day<=n)
            endpoint=(day==n and k<=max_degree)
            face=(BLUE if k<=3 else GOLD) if highlighted else "none"
            if highlighted:
                rect=FancyBboxPatch((x-.462,y-.34),.924,.68,
                    boxstyle="round,pad=0.015,rounding_size=0.075",
                    facecolor=face,edgecolor=INK if endpoint else "none",
                    linewidth=1.7 if endpoint else 0,zorder=1)
                ax.add_patch(rect)
            ax.text(x,y,str(value),
                    ha="center",va="center",fontsize=fontsize,
                    fontweight="bold" if endpoint else "normal",
                    color=INK if highlighted else "#9aa39d",zorder=2)
    ax.set_xlim(-.74,last_row+.74)
    ax.set_ylim(-last_row-.66,1.35)
    fig.text(.58/width,.22/height,
             "Read each column from top to bottom. Below the top 1, each entry is the sum\n"
             "of the entries directly above and above-left (missing entries count as zero).",
             fontsize=10,color=MUTED)
    save_figure(fig,path)

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--days",type=int,default=12,help="Number of days (n >= 1).")
    p.add_argument("--max-degree",type=int,default=6,help="Highest degree shown in Pascal’s triangle (k >= 0).")
    p.add_argument("--output-dir",type=Path,default=ROOT/"figures")
    p.add_argument("--format", choices=("png","svg","pdf"), default="png",
                   help="Use SVG or PDF for large, zoomable diagrams.")
    a=p.parse_args()
    if a.days<1 or a.max_degree<0:
        p.error("Use days >= 1 and max-degree >= 0.")
    a.output_dir.mkdir(parents=True,exist_ok=True)
    plot_four(a.days,a.output_dir/f"christmas_four_readings.{a.format}")
    plot_pascal(a.days,a.max_degree,a.output_dir/f"christmas_pascal_triangle.{a.format}")
    with (a.output_dir/"christmas_gift_counts.csv").open("w",encoding="utf-8",newline="") as f:
        w=csv.writer(f)
        # Include the four-reading table even if the triangle stops before k=3.
        degrees=range(max(3,a.max_degree)+1)
        w.writerow(["days", *[f"degree_{k}" for k in degrees]])
        w.writerows([d,*[gifts(d,k) for k in degrees]] for d in range(1,a.days+1))
    print("Totals:",[gifts(a.days,k) for k in range(a.max_degree+1)])
if __name__=="__main__":
    main()
