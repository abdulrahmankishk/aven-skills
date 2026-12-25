#!/usr/bin/env python3
"""تقويم محتوى ٣٠ يوم: أركان محتوى متبادلة + نوع المنصة + حالة."""
import datetime as dt
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill
from openpyxl.worksheet.datavalidation import DataValidation

PILLARS = ["عقار متاح", "نصيحة مشتري", "قبل/بعد", "سوق وأسعار", "خلف الكواليس", "شهادة عميل"]
PLATFORMS = "إنستجرام,فيسبوك,تيك توك,يوتيوب شورتس,لينكد إن"
GREEN = "0E5C3E"


def main(out="calendar.xlsx", start=None):
    start = start or dt.date.today()
    wb = Workbook(); ws = wb.active; ws.title = "Calendar"
    ws.sheet_view.rightToLeft = True
    head = ["التاريخ", "اليوم", "الركن", "الفكرة", "المنصة", "نوع المحتوى", "الحالة", "ملاحظات"]
    for i, h in enumerate(head, 1):
        c = ws.cell(row=1, column=i, value=h)
        c.font = Font(bold=True, color="FFFFFF"); c.fill = PatternFill("solid", fgColor=GREEN)
        ws.column_dimensions[chr(64+i)].width = [12, 10, 18, 44, 16, 16, 12, 26][i-1]
    days = "الاثنين الثلاثاء الأربعاء الخميس الجمعة السبت الأحد".split()
    for d in range(30):
        day = start + dt.timedelta(days=d)
        r = d + 2
        ws.cell(row=r, column=1, value=day.strftime("%Y-%m-%d"))
        ws.cell(row=r, column=2, value=days[day.weekday()])
        ws.cell(row=r, column=3, value=PILLARS[d % len(PILLARS)])
        ws.cell(row=r, column=6, value="كاروسيل" if d % 3 == 0 else ("ريل" if d % 3 == 1 else "صورة"))
        ws.cell(row=r, column=7, value="مخطط")
    dv = DataValidation(type="list", formula1=f'"{PLATFORMS}"', allow_blank=True)
    ws.add_data_validation(dv); dv.add("E2:E60")
    dv2 = DataValidation(type="list", formula1='"مخطط,مكتوب,مصمم,منشور"', allow_blank=True)
    ws.add_data_validation(dv2); dv2.add("G2:G60")
    wb.save(out)
    print(f"{out} · 30 يوم من {start}")


if __name__ == "__main__":
    import sys
    main(sys.argv[1] if len(sys.argv) > 1 else "calendar.xlsx")
