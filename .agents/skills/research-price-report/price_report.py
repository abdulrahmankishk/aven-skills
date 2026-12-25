#!/usr/bin/env python3
"""تقرير أسعار منطقة: إحصاء سعر المتر لكل منطقة + شارت عربي + إكسل.

  python3 price_report.py listings.csv out_prefix
الأعمدة: area, type, size, price
"""
import sys
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib import font_manager
sys.path.insert(0, "/downloads/skills-library")
from lib.aven import ar_mpl

NASKH = "/usr/share/fonts/truetype/noto/NotoNaskhArabic-Bold.ttf"
font_manager.fontManager.addfont(NASKH)
plt.rcParams["font.family"] = "Noto Naskh Arabic"


def main(src, prefix="price"):
    df = pd.read_csv(src)
    df["price_m2"] = df["price"] / df["size"]
    g = (df.groupby("area")
           .agg(عدد=("price", "size"), متوسط_المتر=("price_m2", "mean"),
                أقل_المتر=("price_m2", "min"), أعلى_المتر=("price_m2", "max"),
                متوسط_السعر=("price", "mean"))
           .round(0).sort_values("متوسط_المتر", ascending=False))
    fig, ax = plt.subplots(figsize=(9, 5), dpi=150)
    vals = g.iloc[:, 1].values
    labels = [ar_mpl(x) for x in g.index]
    bars = ax.barh(labels, vals, color="#0E5C3E")
    ax.invert_yaxis()
    ax.set_title(ar_mpl("متوسط سعر المتر لكل منطقة بالجنيه"), fontsize=14)
    ax.bar_label(bars, fmt="%.0f", padding=4, fontsize=9)
    ax.set_xlim(0, max(vals) * 1.18)
    for s in ("top", "right"):
        ax.spines[s].set_visible(False)
    fig.tight_layout()
    fig.savefig(f"{prefix}-chart.png")
    g.to_excel(f"{prefix}-report.xlsx")
    print(f"{prefix}-chart.png · {prefix}-report.xlsx")
    print(g.head(10).to_string())


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2] if len(sys.argv) > 2 else "price")
