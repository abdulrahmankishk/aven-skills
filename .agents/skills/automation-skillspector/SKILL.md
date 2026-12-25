---
name: automation-skillspector
description: 'SkillSpector — فحص أمان أي سكيل قبل تثبيته'
---

# SkillSpector — فحص أمان أي سكيل قبل تثبيته

**الحالة:** ✅ متثبت وشغّال (١٣ ديسمبر ٢٠٢٦) · **المصدر:** NVIDIA/SkillSpector · **الحاجز القديم اتحل**

## اللي كان محبوس وليه
الأداة كانت بتطلب **بايثون 3.12** وعندنا 3.10.12. الحل: `uv` كان متثبت عندنا، فبنى بايثون 3.12 محليًا:
```bash
uv python install 3.12
uv tool install git+https://github.com/NVIDIA/skillspector.git
export PATH="$HOME/.local/bin:$PATH"
```

## الأمر
```bash
skillspector scan <مسار-السكيل> --no-llm --format json -o /tmp/sp.json
```
`--no-llm` = فحص ستاتيكي مجاني بالكامل (٢٥ محلل: حقن أوامر، تسريب بيانات، صلاحيات زايدة، YARA…). بدون `--no-llm` بيستخدم موديل = مدفوع.

## إزاي تقرا النتيجة
```bash
python3 -c "import json;d=json.load(open('/tmp/sp.json'));r=d['risk_assessment'];print(r['score'],r['severity'],r['recommendation'],'| issues:',len(d['issues']))"
```
- **score** من ١٠٠ (الأقل أنضف) · **severity**: LOW/MEDIUM/HIGH · **recommendation**: SAFE/REVIEW/REJECT.
- **coverage**: لازم `100%` — لو أقل، في ملفات ما اتفحصتش.

## تجربة حقيقية
على `social/10-linkedin-agent/skills/li-human`: **score 7 · LOW · SAFE**، تغطية ١٠٠٪، وملاحظة واحدة (LP3): السكيل مبيعلنش نطاق أدواته (`permissions`/`allowed-tools`) رغم إن فيه كود. ملاحظة إدارية مش ثغرة.

## الروتين
أي سكيل جديد من مصدر خارجي: **افحصه الأول**، وخُد النتيجة في التقرير. مفيش تثبيت من غير فحص.
