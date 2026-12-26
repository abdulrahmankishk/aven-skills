# fastsh — مسرّع أوامر الوكلاء على ويندوز

**مش سكيل** — أداة، مسجّلة هنا كمرجع.

- الريبو: https://github.com/QwinkleTee/fastsh · Releases: https://github.com/QwinkleTee/fastsh/releases/latest
- الرخصة: **MIT** · **★2,886** · الإصدار **v2.0.3** (٢٣ ديسمبر ٢٠٢٦)
- إيه هي: برنامج Rust واحد (`.exe`) بيفضل شغّال ويستقبل أوامر الوكيل بدل فتح شِل جديد لكل أمر — ٥٩ أمر جاهز + تنفيذ مجمّع + smart_digest + MCP server.
- التسطيب (ويندوز فقط): نزّل `fastsh-windows-x86_64.exe` (أو arm64) -> **قارن SHA256** بـ`SHA256SUMS.txt` -> `install --dry-run` -> `install --with-rules` -> اقفل Claude Code وافتحه.
- الإزالة: `fastsh uninstall` · التحديث: `fastsh update --check`
- **الملف مش موقّع رقميًا** — SmartScreen ممكن يحذّر؛ متتجاهلش التحذير قبل التحقق من الهاش.
- **مفيش نسخة لينكس/ماك** — ويندوز فقط (المشكلة أصلًا ويندوز).
- **الحالة:** شغال · مجاني · محتاج تسطيب يدوي على جهاز المالك.
