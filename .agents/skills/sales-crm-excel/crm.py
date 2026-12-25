#!/usr/bin/env python3
"""CRM إكسل جاهز: ليدز + صفقات + متابعات، بقوايم منسدلة ومعادلات."""
import sys
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment
from openpyxl.worksheet.datavalidation import DataValidation
from openpyxl.utils import get_column_letter

GREEN = "0E5C3E"
HEAD = ["التاريخ", "الاسم", "التليفون", "المصدر", "المنطقة", "الميزانية",
        "المرحلة", "آخر تواصل", "المتابعة التالية", "ملاحظات"]
STAGES = ["جديد,تم تواصل,معاينة,تفاوض,حجز,تم البيع,مرفوض"]


def style(ws, headers, widths=None):
    for i, h in enumerate(headers, 1):
        c = ws.cell(row=1, column=i, value=h)
        c.font = Font(bold=True, color="FFFFFF")
        c.fill = PatternFill("solid", fgColor=GREEN)
        c.alignment = Alignment(horizontal="center")
        ws.column_dimensions[get_column_letter(i)].width = (widths or {}).get(i, 16)
    ws.freeze_panes = "A2"
    ws.row_dimensions[1].height = 26


def main(out="crm.xlsx"):
    wb = Workbook()
    ws = wb.active
    ws.title = "Leads"
    style(ws, HEAD, {2: 22, 6: 14, 9: 18, 10: 34})
    dv = DataValidation(type="list", formula1=f'"{STAGES[0]}"', allow_blank=True)
    ws.add_data_validation(dv)
    dv.add("G2:G500")
    ws["L1"] = "لوحة"
    ws["L2"] = "عدد الليدز"; ws["M2"] = "=COUNTA(B2:B500)"
    ws["L3"] = "تم البيع"; ws["M3"] = '=COUNTIF(G2:G500,"تم البيع")'
    ws["L4"] = "قيد المتابعة"; ws["M4"] = '=COUNTIF(G2:G500,"تم تواصل")+COUNTIF(G2:G500,"معاينة")+COUNTIF(G2:G500,"تفاوض")'
    for r in range(2, 5):
        ws[f"L{r}"].font = Font(bold=True)
    ws2 = wb.create_sheet("Deals")
    style(ws2, ["التاريخ", "العميل", "العقار", "سعر البيع", "نسبة العمولة", "العمولة", "الحالة"],
          {3: 30, 4: 16, 5: 14, 6: 16})
    for r in range(2, 60):
        ws2[f"F{r}"] = f"=IF(D{r}=\"\",\"\",D{r}*E{r})"
        ws2[f"E{r}"].number_format = "0.0%"
        ws2[f"D{r}"].number_format = "#,##0"
        ws2[f"F{r}"].number_format = "#,##0"
    ws2["D60"] = "الإجمالي"; ws2["D60"].font = Font(bold=True)
    ws2["F60"] = "=SUM(F2:F59)"; ws2["F60"].font = Font(bold=True)
    ws3 = wb.create_sheet("Activities")
    style(ws3, ["التاريخ", "العميل", "نوع النشاط", "النتيجة", "الخطوة الجاية"], {3: 22, 5: 34})
    dv2 = DataValidation(type="list", formula1='"مكالمة,واتساب,معاينة,إيميل,اجتماع"', allow_blank=True)
    ws3.add_data_validation(dv2); dv2.add("C2:C500")
    wb.save(out)
    print(f"{out} · 3 شيتات جاهزة")


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else "crm.xlsx")
