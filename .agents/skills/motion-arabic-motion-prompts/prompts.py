#!/usr/bin/env python3
"""مكتبة برومبتات موشن معرّبة بستايل Aven.
  python3 prompts.py --list
  python3 prompts.py --move chart --data output/prices.csv --title "أسعار النرجس"
  python3 prompts.py --move title --text "التجمع الخامس بس. وبأرقام."
"""
import argparse
BRAND = dict(font="Cairo", green="#0E5C3E", gold="#C6A15B", sand="#F6F3EC")
P = {
 "title": ("عنوان حركي", "حرّك العنوان «{text}» كلمة كلمة: كل كلمة تطلع من ماسك لفوق ٤٠ بكسل، بين كل كلمة والتانية ٦ فريمات، ease-out. خلفية {sand}، النص {green}، 1080×1920، 30fps. خط {font}. الكلمة الأخيرة بس بـ{gold}."),
 "captions": ("كابشن كلمة بكلمة", "هفهم الفيديو المرفق. حط كابشن بولد على كل كلمة، ولوّن الكلمات المهمة (الأسعار والأماكن) بـ{gold}. خلي الكابشن في التلت الأوسط من الكادر، وبخط {font}."),
 "chart": ("شريط بياني متحرك", "حوّل الـCSV المرفق ({data}) لشريط بياني متحرك: كل عمود يطلع لوحده والرقم بيعد لفوق معاه. لوّن أعلى عمود بـ{gold} والباقي {green}. حط العنوان «{title}» فوق. خلفية {sand}. صدّر MP4 1080×1920."),
 "lowerthird": ("شريط اسم (lower third)", "ضيف شريط سفلي على فيديو التسجيل: الاسم «{name}» والمسمى «{role}»، يدخل عند 0:01، يقف ٤ ثواني، ويخرج. الشريط {green} والنص أبيض بخط {font}. صدّره overlay شفاف."),
 "counter": ("عدّاد أرقام", "حرّك الرقم من 0 لـ{number}، ease-out، وحواليه حلقة تتكمل، ونقط صغيرة تتفرقع لما يوصل. خلفية شفافة، {green} للأرقام، {gold} للحلقة. 1080×1920."),
 "zoom": ("زوم على تفصيلة", "خد السكرين شوت المرفق، حرّك مؤشر على {target}، اعمل زوم ٢.٥× وحدد عليه بدايرة {gold}. ease ناعم داخل وخارج، ٤ ثواني."),
 "logo": ("لوجو ستينج", "اعمل ستينج ٣ ثواني لـ«Aven Properties»: ١٢ شعاع يطلعوا من النص، بعدها الاسم يدخل من الشمال بمسحة، وآخر حاجة لمعة ضوء واحدة. {green} على {sand}. 1080×1080."),
 "walkthrough": ("مقدمة عقار", "اعمل مقدمة ٢٠ ثانية لعقار {type} في {area} من الصور المرفقة: خطة الكادرات الأول (واجهة ← صالة ← مطبخ ← غرفة ← سعر) وورّيني الخطة قبل التنفيذ. حركة كاميرا هادية، سعر المتر يظهر في الآخر، خط {font}."),
}
def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--move", choices=list(P)); ap.add_argument("--list", action="store_true")
    ap.add_argument("--text", default="التجمع الخامس بس. وبأرقام."); ap.add_argument("--data", default="prices.csv")
    ap.add_argument("--title", default="أسعار التجمع الخامس"); ap.add_argument("--name", default="عبدالرحمن كشك")
    ap.add_argument("--role", default="وسيط عقاري · Aven Properties"); ap.add_argument("--number", default="١٢٠")
    ap.add_argument("--target", default="السعر"); ap.add_argument("--type", default="شقة"); ap.add_argument("--area", default="النرجس")
    a = ap.parse_args()
    if a.list or not a.move:
        for k, (n, _) in P.items(): print(f"{k:12s} — {n}")
        return
    name, tpl = P[a.move]
    print(f"# {name}\n\n{tpl.format(**BRAND, **vars(a))}\n\n> خليها كده لو بتستخدم Claude Code مع Remotion. لو هتنفذها هنا: ffmpeg للكابشن والزوم، و{motion_note()}")
def motion_note(): return "Remotion في /downloads/tools/reel-studio للحركات المعقدة"
if __name__ == "__main__":
    main()
