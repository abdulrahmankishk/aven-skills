# مكتبة Aven Properties — ٢٤٣ مهارة

نفس الزيب بيشتغل بطريقتين: على **Claude Code** (كمبيوتر)، وعلى **claude.ai** (ويب + موبايل).

## أ) على Claude Code (ويندوز) — دبل كليك واحد

**١)** فك الضغط في أي فولدر.
**٢)** **دبل كليك على `INSTALL.bat`**.
**٣)** اقفل Claude Code وافتحه تاني، واكتب `/skills`.

`INSTALL.bat` بيعمل كل حاجة لوحده:
- بينسخ الـ٢٤٣ مهارة لـ`%USERPROFILE%\.claude\skills`، وبيطبع العدد.
- لو **Claude Code** مش مسطّب: بيتأكد من **Node** الأول. لو مش موجود، بيسطّبه — الأول بـ`winget` (`OpenJS.NodeJS.LTS`)، ولو winget مش موجود أو فشل بينزّل نسخة **portable** من nodejs.org في `%LOCALAPPDATA%\aven-node` ويضيفها للـPATH **من غير صلاحيات أدمن**.
- بعدها `npm install -g @anthropic-ai/claude-code` (بيتسطب في `%APPDATA%\npm`).
- بيسأل في الآخر: عايز توصّل **FreeLLMAPI**؟ **Y/N** — لو N مفيش أي مفتاح بيتحفظ.
- الشاشة بتقف في الآخر لحد ما تقرا النتيجة.

ماك / لينكس (بدون دبل كليك):
```bash
bash install-mac-linux.sh
```

## ب) على claude.ai (ويب + تطبيق الموبايل) — ٣ خطوات

**١)** افتح **claude.ai/plugins** من متصفح على كمبيوتر (أو من تطبيق الديسكتوب).
**٢)** `Add` ← `Upload plugin` ← اختار **نفس الزيب** ده. (الزيب فيه `.claude-plugin/plugin.json`، فبيتقبل كـplugin عادي.)
**٣)** بعد الرفع المهارات بتشتغل في الشات على الويب والديسكتوب **وتطبيق Claude على الأندرويد**.

كل التفاصيل والقيود واللي مش متأكد منه في **`MOBILE-ANDROID.md`** (ومعه `Aven-Mobile-Android.pdf`).

## FreeLLMAPI (اختياري — Claude Code بس)

```powershell
powershell -ExecutionPolicy Bypass -File .\install-windows.ps1 -FreeLLMAPI
```
```bash
bash install-mac-linux.sh --freellmapi
```

السكربت بيسألك على **Unified API Key** من تطبيق FreeLLMAPI، وبيحفظ ٣ متغيرات:
`ANTHROPIC_BASE_URL` و`ANTHROPIC_AUTH_TOKEN` و`CLAUDE_CODE_AUTO_MODE_SERVER`.
لازم التطبيق يكون شغال على `http://localhost:31415` قبل ما تفتح Claude Code.
للإلغاء: امسح المتغيرات دي (ويندوز: من Environment Variables، ماك/لينكس: البلوك المحصور بين `# >>> freellmapi (aven)` و`# <<< freellmapi (aven)` في `~/.zshrc` أو `~/.bashrc`).

## إزاي تستخدم المهارة

- Claude Code بيقرا اسم ووصف كل مهارة، ولو طلبك داخل في مهارة بيستخدمها لوحده.
- أو ناديها بالاسم: `/sales-lead-qualification` (جوه plugin على claude.ai: `aven-skills:sales-lead-qualification`).
- كل مهارة = فولدر فيه `SKILL.md` (+ ملفات مساعدة لو موجودة).

## ملاحظات

- **حد القائمة:** Claude Code بيعرض المهارات في قائمة سقفها ~٣٠,٠٠٠ حرف. مكتبتنا ~٢٢,٧٠٠ حرف (وبتزيد لـ~٢٥,٧٠٠ لو مسطبة كـplugin)، فكل الـ٢٤٣ بتظهر. لو ضفت مهارات كتير جديدة، قصّر الأوصاف وإلا اللي في آخر القائمة هيختفي منها.
- الأسماء إنجليزي صغير بشرطات ومطابقة لاسم الفولدر، والأوصاف عربي قصير (أقل من ٥٥ حرف) عشان الكل يبان.
- `skills-index.csv`: كل مهارة + مصدرها في المكتبة + وصفها.
- مش محتاج إنترنت وقت التسطيب على Claude Code، ومفيش أي حساب أو دفع.
