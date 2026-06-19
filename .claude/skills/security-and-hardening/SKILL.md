---
name: security-and-hardening
description: Xavfsizlik auditi va mustahkamlash uslubi. Use when handling user input,
             authentication, sessions, data storage, file uploads, secrets, or before shipping.
---

# Security & Hardening

## Overview
Web-blog uchun xavfsizlik auditi uslubi. Asosiy manba — `.claude/references/security-checklist.md`
(har band bo'yicha tekshir). Bu skill jarayon va tahdid-modelni beradi.

## Jarayon
1. **Hujum yuzasini xarita qil** — kirish nuqtalari: formalar, API route'lar, query/path, cookie, fayl yuklash, 3rd-party webhook.
2. **Har nuqta uchun** checklistni qo'lla (input, authz, injection, secrets).
3. **Topilmani belgila:** `[CRITICAL|HIGH|MEDIUM|LOW] fayl:satr — muammo — ta'sir — tuzatish`.
4. **Tasdiqla** — har topilma uchun ekspluatatsiya stsenariysi yoki PoC fikri ber (ishonchni oshirish).

## Tahdid modeli (blog)
- Anonim o'quvchi → faqat o'qiy oladi; mutatsiya yo'q.
- Ro'yxatdan o'tgan foydalanuvchi → o'z izoh/profilini boshqaradi (IDOR xavfi).
- Admin/muallif → maqola CRUD; XSS (boy matn), fayl yuklash xavfi.
- Tashqi → CSRF, brute-force, bot/spam izohlar, rate-limit.

## Eng ko'p uchraydigan (blog)
- Boy matn / markdown render orqali **stored XSS** — sanitizatsiya majburiy.
- Izoh spam / rate-limit yo'qligi.
- Admin route'larda authz tekshiruvi tushib qolishi.
- Sirning client bundlega tushishi (`NEXT_PUBLIC_*` xatosi).

## Chiqish
Topilmalar ro'yxati + ustuvorlik + qisqa tuzatish rejasi. CRITICAL/HIGH → merge gate bloklaydi.
