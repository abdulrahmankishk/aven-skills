#!/usr/bin/env python3
"""فاتورة عمولة سمسرة (إكسل) بمعادلات وترقيم تلقائي.

  python3 invoice.py --no 2026-014 --client "أ. محمد" --property "فيلا النرجس" \
      --price 8500000 --rate 0.025 --out inv.xlsx
"""
import argparse
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side

GREEN = "0E5C3E"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--no", default="2026-001")
    ap.add_argument("--client", default="")
    ap.add_argument("--property", default="")
    ap.add_argument("--price", type=float, default=0)
    ap.add_argument("--rate", type=float, default=0.025)
    ap.add_argument("--out", default="invoice.xlsx")
    a = ap.parse_args()
    wb = Workbook(); ws = wb.active; ws.title = "فاتورة"
    ws.sheet_view.rightToLeft = True
    ws.column_dimensions["A"].width = 3
    for col, w in zip("BCDE", (26, 22, 18, 18)):
        ws.column_dimensions[col].width = w
    ws["C2"] = "AVEN PROPERTIES"; ws["C2"].font = Font(size=20, bold=True, color=GREEN)
    ws["C3"] = "التجمع الخامس · بلازا مول · مكتب 209"
    ws["C4"] = "فاتورة عمولة وساطة عقارية"
    ws["C4"].font = Font(size=14, bold=True)
    ws["E2"] = "رقم:"; ws["E3"] = a.no
    rows = [("العميل", a.client), ("العقار", a.property), ("سعر البيع", a.price),
            ("نسبة العمولة", a.rate), ("العمولة المستحقة", None)]
    r = 6
    for label, val in rows:
        ws[f"C{r}"] = label; ws[f"C{r}"].font = Font(bold=True)
        ws[f"D{r}"] = val
        if label == "سعر البيع":
            ws[f"D{r}"].number_format = "#,##0"
        if label == "نسبة العمولة":
            ws[f"D{r}"].number_format = "0.0%"
        if label == "العمولة المستحقة":
            ws[f"D{r}"] = f"=D8*D9"
            ws[f"D{r}"].number_format = "#,##0"
            ws[f"D{r}"].font = Font(bold=True, size=13, color=GREEN)
            for c in ("C", "D"):
                ws[f"{c}{r}"].fill = PatternFill("solid", fgColor="EAF3EE")
        r += 1
    ws["C12"] = "التوقيع: ____________________"
    ws["C14"] = "شكرًا لتعاملكم مع Aven Properties"
    wb.save(a.out)
    print(f"{a.out} · العمولة = {a.price*a.rate:,.0f} جنيه")


if __name__ == "__main__":
    main()
