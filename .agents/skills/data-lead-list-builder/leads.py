#!/usr/bin/env python3
"""ينضّف ويوحّد قايمة ليدز (CSV) ويطلع إكسل جاهز + تقرير جودة.

  python3 leads.py raw.csv clean.xlsx
الأعمدة المتوقعة: company, contact, role, email, phone, website, area, source, notes
"""
import re, sys
import pandas as pd

COLS = ["company", "contact", "role", "email", "phone", "website", "area", "source", "notes"]
FREE = {"gmail.com", "yahoo.com", "hotmail.com", "outlook.com", "icloud.com", "live.com"}


def norm_phone(p):
    if pd.isna(p):
        return ""
    d = re.sub(r"[^\d+]", "", str(p))
    d = d.replace("+", "")
    if d.startswith("0020"):
        d = d[4:]
    if d.startswith("20"):
        d = d[2:]
    if d.startswith("0"):
        d = d[1:]
    return f"+20{d}" if len(d) == 10 else (str(p) or "")


def main(src, out):
    df = pd.read_csv(src, engine="python", on_bad_lines="skip").reindex(columns=COLS).fillna("")
    for c in COLS:
        df[c] = df[c].astype(str).str.strip()
    df["email"] = df["email"].str.lower()
    bad_email = ~df["email"].str.match(r"^[\w.+-]+@[\w-]+\.[\w.]+$") & (df["email"] != "")
    df["phone"] = df["phone"].map(norm_phone)
    df["domain"] = df["email"].str.split("@").str[-1]
    df["type"] = df["domain"].map(lambda d: "شخصي" if d in FREE else ("شركة" if d else ""))
    df["valid_email"] = ~bad_email
    before = len(df)
    df = df.drop_duplicates(subset=["email"]).drop_duplicates(subset=["phone"])
    df = df[(df["company"] != "") | (df["email"] != "")]
    with pd.ExcelWriter(out, engine="openpyxl") as w:
        df.drop(columns=["domain"]).to_excel(w, index=False, sheet_name="Leads")
    print(f"دخل {before} · خرج {len(df)} · مكرر/فاضي {before-len(df)}")
    print(f"إيميل غير صالح: {int(bad_email.sum())} · شخصي: {int((df['type']=='شخصي').sum())} · شركة: {int((df['type']=='شركة').sum())}")
    print(f"معاه تليفون: {int((df['phone']!='').sum())}")


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2] if len(sys.argv) > 2 else "leads_clean.xlsx")
