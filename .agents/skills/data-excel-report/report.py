#!/usr/bin/env python3
"""إكسل منسّق من أي CSV: هيدر ملوّن، تجميد، فلتر، إجماليات."""
import sys
import pandas as pd
from openpyxl.styles import Font, PatternFill, Alignment
from openpyxl.utils import get_column_letter

GREEN = "0E5C3E"


def main(src, out):
    df = pd.read_csv(src)
    with pd.ExcelWriter(out, engine="openpyxl") as w:
        df.to_excel(w, index=False, sheet_name="Data")
        ws = w.sheets["Data"]
        for i, col in enumerate(df.columns, 1):
            c = ws.cell(row=1, column=i)
            c.font = Font(bold=True, color="FFFFFF", name="Calibri", size=11)
            c.fill = PatternFill("solid", fgColor=GREEN)
            c.alignment = Alignment(horizontal="center", vertical="center")
            width = max(len(str(col)) + 4, int(df[col].astype(str).str.len().max() or 8) + 3)
            ws.column_dimensions[get_column_letter(i)].width = min(width, 42)
        ws.freeze_panes = "A2"
        ws.auto_filter.ref = ws.dimensions
        ws.row_dimensions[1].height = 24
    print(f"{out} · {len(df)} صف · {len(df.columns)} عمود")


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2] if len(sys.argv) > 2 else "report.xlsx")
