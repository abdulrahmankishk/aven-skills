# مكتبة Aven Properties — ٤١٧ مهارة

نفس الزيب بيشتغل بطريقتين: على **Claude Code** (كمبيوتر ويندوز)، وعلى **تطبيق/موقع Claude** (الشات).

## الفرق في سطر واحد
- **تطبيق Claude (الشات):** المهارات بتشتغل في أي محادثة على الويب والموبايل — بس الرفع **مهارة مهارة** من قائمة Skills، أو **زيب واحد كبير** لو رفعته كـ**Plugin**.
- **Claude Code (الكمبيوتر):** بيقرا المهارات من فولدر على الجهاز، وبتتنادى بأمر `/اسم-المهارة` — وده اللي `INSTALL.bat` بيعمله.

---

## أ) Claude Code على ويندوز — دبل كليك واحد

**١)** فك الضغط في أي فولدر.
**٢)** **دبل كليك على `INSTALL.bat`**.
**٣)** اقفل Claude Code وافتحه تاني، واكتب `/skills` للتأكد.

`INSTALL.bat` بيعمل كل حاجة لوحده:
- بينسخ الـ**٤١٧ مهارة** لـ`%USERPROFILE%\.claude\skills` وبيطبع العدد.
- لو **Claude Code** مش مسطّب: بيتأكد من **Node**، ولو مش موجود بيسطّبه (`winget` ثم نسخة portable من غير أدمن).
- بعدها `npm install -g @anthropic-ai/claude-code`.
- بيسأل في الآخر عن **FreeLLMAPI** (Y/N) — لو N مفيش أي مفتاح بيتحفظ.
- الشاشة بتقف لحد ما تقرا النتيجة.

ماك / لينكس: `bash install-mac-linux.sh`

## ب) تطبيق Claude (الشات) — مسارين

### ب‑١) Skills — مهارة واحدة كل مرة
1. **Settings → Capabilities** وفعّل **Code execution and file creation** (في التصميم الجديد اسمه **Create and edit files**).
2. افتح **قائمة الـSkills** بتاعتك.
3. **Add** ← ارفع **زيب فيه فولدر مهارة واحدة** (الفولدر في أعلى الزيب، واسمه = `name` جوه `SKILL.md`).
4. كرّر لكل مهارة عايزها. **مفيش رفع جماعي هنا.**

### ب‑٢) Plugins — الزيب كله مرة واحدة ✅
1. افتح **claude.ai/plugins**.
2. **Add** ← **Upload plugin** ← اختار **نفس الزيب الكبير** ده.
3. المهارات كلها تتسطّب مرة واحدة وتشتغل في الشات.

> **إجابة السؤال المباشر:** رفع الزيب الكبير بياخد كل المهارات مرة واحدة **لو رفعته كـPlugin**. أما من قائمة **Skills** فالرفع واحد‑واحد.

---

## جوه الزيب
- `skills/` — ٤١٧ مهارة (كل واحدة فولدر فيه `SKILL.md`).
- `.claude-plugin/plugin.json` — بيخلي الزيب يتقبل كـplugin.
- `INSTALL.bat` · `install-windows.ps1` · `install-mac-linux.sh`
- `tools/` — FreeLLMAPI · RTK · Headroom · Caveman · OmniRoute · Claude Code Router
- `integrations/` — ١٤ صفحة تكامل (Gmail · Calendar · Drive · Sheets · Notion · Linear · GitHub · Slack · WhatsApp · Instagram · Facebook · LinkedIn · TikTok · Canva)
- `skills-index.csv` — فهرس الأسماء والأوصاف.
- `README.md` (ده) · `MOBILE-ANDROID.md` · `Aven-Mobile-Android.pdf`

## قواعد المكتبة
- **مجاني فقط.** أي أداة محتاجة فلوس أو مفتاح API مسجّلة «مدفوعة — متستخدمش».
- **مفيش أي مفتاح أو توكن** جوه الزيب.
- أوصاف المهارات قصيرة (≤٥٥ حرف) عشان كل المهارات تظهر في قائمة Claude Code.
