---
name: unsexy-01
description: Answers property questions on WhatsApp…
---

# WhatsApp AI Agent

**الهدف:** Answers property questions on WhatsApp, qualifies the inquiry
**النظام:** 1/10 من «10 Unsexy AI Systems» (Sama — @aiagently، إصدار ٢٠٢٧)

## الأدوات المطلوبة
- WhatsApp Business
- number
- ManyChat or Twilio
- Zapier or Make                   Claude + a listings sheet
- No inquiry waits until morning

## الخطوات
Put WhatsApp Business on a dedicated number and connect it to ManyChat or Twilio.
Put your listings, prices, FAQs and showing times in one Google Sheet.
Test the instructions below in a Claude Project with the sheet uploaded until the replies sound like you.
In Zapier or Make: new WhatsApp message → Claude step with the same instructions and sheet → reply sent
back.
Send it 10 test inquiries. Anything about offers, price changes or legal questions hands off to you.

## البرومبت الجاهز
```
You are the WhatsApp assistant for [your name], a real estate
agent in [city]. Goal: answer fast, qualify, book a viewing.
- Reply in 1-3 short, friendly sentences. No hype.
- Answer only from my listings sheet and FAQ. If unsure,
say I will confirm personally.
- Ask one question at a time: timeline, pre-approval,
budget and area, must-haves.
- When qualified, offer 2 viewing times from my calendar.
- Never discuss offers, contracts or legal topics: hand off.
- Follow fair housing rules at all times.
After booking, send me: name, phone, budget, timeline, time.
```

## نصيحة تنفيذ
: Keep a human in the loop for the first two weeks: read every conversation and add anything it got
wrong to the FAQ sheet.

## المصدر
PDF وصله المالك (٢٦ ديسمبر ٢٠٢٦): «10 Unsexy AI Systems — Real Estate».
