#!/usr/bin/env python3
"""يولّد تسلسل متابعة ٥ رسائل لعميل واحد.
  python3 followup.py --name "أ. محمد" --area النرجس --alt "شقة الطلائع 3.3م"
"""
import argparse
def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--name", required=True); ap.add_argument("--area", required=True)
    ap.add_argument("--alt", default="وحدة أرخص ١٠٪ في نفس المنطقة")
    a = ap.parse_args()
    msgs = [
        ("يوم ١", f"أهلاً {a.name}، بعتلك كارت {a.area} تاني — لقيت وقت تراجعه؟"),
        ("يوم ٣", f"معلومة تفيدك: متوسط سعر المتر في {a.area} النهاردة أعلى من اللي كلمتك عليه. لو تحب أبعتلك التقرير."),
        ("يوم ٧", f"لقيتلك بديل قريب: {a.alt}. تحب أشوفه معاك؟"),
        ("يوم ١٤", f"{a.name}، لو لسه بتدوّر — قولّي الميزانية اللي ارتحت لها وأنا أفلتر بنفسي وأبعتلك ٣ بس."),
        ("يوم ٢١", f"هقفل ملفك مؤقتًا عشان مش أزعجك. كلمني في أي وقت تحتاج {a.area} وأنا جاهز."),
    ]
    for day, m in msgs: print(f"**{day}** — {m}\n")
    print("قاعدة: ٥ رسائل حد أقصى، ومتبعتش لحد قال مش مهتم.")

if __name__ == "__main__":
    main()
