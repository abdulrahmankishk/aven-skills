#!/usr/bin/env python3
"""تحليل حساب منافس من أرقامه الظاهرة (يدوي) → إكسل + توصيات.
  python3 audit.py audit.xlsx
الأعمدة: name, followers, avg_likes, posts_week, video_share
"""
import sys
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill
def main():
    out = sys.argv[1] if len(sys.argv) > 1 else "audit.xlsx"
    wb = Workbook(); ws = wb.active; ws.title = "Audit"; ws.sheet_view.rightToLeft = True
    head = ["المنافس", "متابعين", "متوسط لايكات", "بوستات/أسبوع", "نسبة الفيديو %", "تفاعل %", "تقييم"]
    for i, h in enumerate(head, 1):
        c = ws.cell(row=1, column=i, value=h); c.font = Font(bold=True, color="FFFFFF")
        c.fill = PatternFill("solid", fgColor="0E5C3E"); ws.column_dimensions[chr(64+i)].width = 18
    for r in range(2, 9):
        ws[f"F{r}"] = f"=IF(B{r}=0,\"\",ROUND(C{r}/B{r}*100,2))"
        ws[f"G{r}"] = f"=IF(F{r}=\"\",\"\",IF(F{r}>=3,\"قوي\",IF(F{r}>=1,\"متوسط\",\"ضعيف\")))"
    ws.freeze_panes = "A2"; wb.save(out); print(out, "· جاهز")
if __name__ == "__main__":
    main()
