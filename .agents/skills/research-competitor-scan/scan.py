#!/usr/bin/env python3
"""ملف مسح منافسين جاهز (إكسل) بمعدلات محسوبة.
  python3 scan.py competitors.xlsx
الأعمدة: name, followers, posts_week, avg_likes, top_post, content_type, notes
"""
import sys
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill
HEAD = ["المنافس", "متابعين", "بوستات/أسبوع", "متوسط لايكات", "نسبة التفاعل %", "أعلى بوست وليه", "نوع المحتوى", "ملاحظات"]
def main():
    out = sys.argv[1] if len(sys.argv) > 1 else "competitors.xlsx"
    wb = Workbook(); ws = wb.active; ws.title = "Competitors"; ws.sheet_view.rightToLeft = True
    for i, h in enumerate(HEAD, 1):
        c = ws.cell(row=1, column=i, value=h)
        c.font = Font(bold=True, color="FFFFFF"); c.fill = PatternFill("solid", fgColor="0E5C3E")
        ws.column_dimensions[chr(64+i)].width = [22, 12, 14, 14, 14, 34, 18, 26][i-1]
    for r in range(2, 8):
        ws[f"E{r}"] = f"=IF(B{r}=0,\"\",ROUND(D{r}/B{r}*100,2))"
    ws.freeze_panes = "A2"; wb.save(out)
    print(out, "· جاهز لـ٦ منافسين · عمود التفاعل بيتحسب لوحده")
if __name__ == "__main__":
    main()
