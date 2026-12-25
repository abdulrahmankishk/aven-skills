#!/usr/bin/env python3
"""تقرير أسبوعي ماركداون من CRM (leads sheet) — للمراجعة السريعة."""
import sys
import pandas as pd


def main(src):
    df = pd.read_excel(src, sheet_name="Leads").dropna(how="all")
    for c in ("المرحلة", "المنطقة", "المصدر"):
        if c in df:
            df[c] = df[c].fillna("").astype(str).str.strip()
    total = len(df)
    st = df["المرحلة"].value_counts().to_dict() if "المرحلة" in df else {}
    print(f"# التقرير الأسبوعي\n\n- إجمالي الليدز: {total}")
    for k, v in st.items():
        if str(k).strip():
            print(f"- {k}: {v}")
    if "المنطقة" in df:
        print("\n## التوزيع حسب المنطقة")
        for k, v in df["المنطقة"].value_counts().head(6).items():
            if str(k).strip():
                print(f"- {k}: {v}")
    if "المصدر" in df:
        print("\n## المصادر")
        for k, v in df["المصدر"].value_counts().head(6).items():
            if str(k).strip():
                print(f"- {k}: {v}")


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else "crm.xlsx")
