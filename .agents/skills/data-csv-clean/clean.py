#!/usr/bin/env python3
"""تنظيف عام لأي CSV: مسافات، أرقام عربية، تكرار، خلايا فاضية → إكسل."""
import re, sys
import pandas as pd

AR = str.maketrans("٠١٢٣٤٥٦٧٨٩", "0123456789")


def main(src, out):
    df = pd.read_csv(src, dtype=str, engine="python", on_bad_lines="skip").fillna("")
    for c in df.columns:
        df[c] = (df[c].map(lambda v: str(v).translate(AR).strip())
                      .str.replace(r"\s+", " ", regex=True))
    n0 = len(df)
    df = df.drop_duplicates()
    df = df[~(df == "").all(axis=1)]
    with pd.ExcelWriter(out, engine="openpyxl") as w:
        df.to_excel(w, index=False, sheet_name="Clean")
    print(f"{n0} صف → {len(df)} صف بعد التنظيف · {len(df.columns)} عمود")


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2] if len(sys.argv) > 2 else "clean.xlsx")
