#!/usr/bin/env python3
"""يحلل سجل نشرك ويقول أفضل ساعات (من CSV: date,hour,reach).
  python3 best_time.py posts.csv
"""
import sys, pandas as pd
def main():
    df = pd.read_csv(sys.argv[1])
    g = df.groupby("hour")["reach"].agg(["mean", "count"]).sort_values("mean", ascending=False)
    print("أفضل ساعات النشر (متوسط الوصول):")
    for h, row in g.head(5).iterrows():
        print(f"  {int(h):02d}:00 → متوسط {row['mean']:.0f} · {int(row['count'])} بوست")
    best = int(g.index[0])
    print(f"\nالتوصية: انشر {best:02d}:00 لمدة أسبوعين وقارن بمتوسطك الحالي ({df['reach'].mean():.0f}).")
    print("لو الفرق أقل من ١٠٪، التوقيت مش مشكلتك — المحتوى هو.")
if __name__ == "__main__":
    main()
