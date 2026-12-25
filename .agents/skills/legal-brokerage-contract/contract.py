#!/usr/bin/env python3
"""قالب عقد سمسرة عقارية (docx) جاهز للمراجعة القانونية.

  python3 contract.py --owner "أ. أحمد" --broker "Aven Properties" --out contract.docx
"""
import argparse
from docx import Document
from docx.shared import Pt
from docx.enum.text import WD_ALIGN_PARAGRAPH

SECTIONS = [
 ("البند الأول — طرفا العقد",
  "الطرف الأول: {owner} (المالك) — الطرف الثاني: {broker} (الوسيط العقاري)."),
 ("البند الثاني — العقار محل الوساطة",
  "العقار الكائن في: ................ ، ومساحته: ...... م² ، ورقم الوحدة: ...... ."),
 ("البند الثالث — نطاق العمل",
  "يلتزم الطرف الثاني بتسويق العقار وعرضه على المشترين المحتملين وتنظيم المعاينات ومتابعة إجراءات البيع حتى التوقيع."),
 ("البند الرابع — العمولة",
  "يلتزم الطرف الأول بسداد عمولة قدرها ....% من قيمة البيع النهائي، تُستحق عند إتمام التعاقد، وتُسدد خلال .... يومًا من التوقيع."),
 ("البند الخامس — مدة العقد",
  "مدة هذا العقد .... شهرًا من تاريخ التوقيع، وتُجدد بموافقة كتابية من الطرفين."),
 ("البند السادس — الاستبعاد",
  "لا تُستحق العمولة إذا باع المالك العقار لمشترٍ تعاقد معه قبل بدء هذا العقد أو من خلال وسيط آخر بموجب عقد سابق."),
 ("البند السابع — السرية والبيانات",
  "يلتزم الطرفان بالمحافظة على سرية بيانات التعامل، وبمعالجة البيانات الشخصية وفق قانون حماية البيانات الشخصية رقم ١٥١ لسنة ٢٠٢٠."),
 ("البند الثامن — حل النزاع",
  "تختص محاكم ...... بأي نزاع ينشأ عن تفسير أو تنفيذ هذا العقد."),
]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--owner", default="................")
    ap.add_argument("--broker", default="Aven Properties")
    ap.add_argument("--out", default="contract.docx")
    a = ap.parse_args()
    doc = Document()
    st = doc.styles["Normal"]
    st.font.name = "Arial"; st.font.size = Pt(12)
    h = doc.add_heading("عقد سمسرة عقارية", 0)
    h.alignment = WD_ALIGN_PARAGRAPH.CENTER
    doc.add_paragraph("أُبرم هذا العقد بتاريخ ..../..../٢٠٢٦ بين كل من:").alignment = WD_ALIGN_PARAGRAPH.RIGHT
    for title, body in SECTIONS:
        p = doc.add_paragraph()
        p.alignment = WD_ALIGN_PARAGRAPH.RIGHT
        r = p.add_run(title); r.bold = True
        p2 = doc.add_paragraph(body.format(owner=a.owner, broker=a.broker))
        p2.alignment = WD_ALIGN_PARAGRAPH.RIGHT
    doc.add_paragraph("\nتوقيع الطرف الأول: ................    توقيع الطرف الثاني: ................")
    doc.save(a.out)
    print(f"{a.out} · {len(SECTIONS)} بند")


if __name__ == "__main__":
    main()
