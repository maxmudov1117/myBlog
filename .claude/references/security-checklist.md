# Security Checklist (web-blog)

`security` agenti har band bo'yicha tekshiradi. Topilma formati: `[SEVERITY] joy:satr — muammo — tuzatish`.

## 1. Input & Output
- [ ] Barcha foydalanuvchi kiritmasi server tomonda validatsiya qilinadimi (zod/schema)?
- [ ] HTML render (maqola matni, izoh) sanitizatsiya qilinganmi? (XSS — `dangerouslySetInnerHTML` xavfi)
- [ ] URL/query/path parametrlari ishonchsiz deb qaraladimi?
- [ ] Faylga yuklash: tur/o'lcham/nom tekshiruvi, xavfsiz saqlash joyi?

## 2. AuthN / AuthZ
- [ ] Sessiya/token xavfsiz saqlanadimi (HttpOnly, Secure, SameSite cookie)?
- [ ] Har himoyalangan route'da avtorizatsiya tekshiruvi bormi (admin vs reader)?
- [ ] IDOR: foydalanuvchi faqat o'z resurslariga kira oladimi?
- [ ] Parol hashlash (bcrypt/argon2), brute-force/rate-limit?

## 3. Injection
- [ ] DB so'rovlari parametrlangan/ORM orqalimi (SQL injection yo'q)?
- [ ] Shell/komanda chaqiruvlarida foydalanuvchi kiritmasi yo'qmi?
- [ ] Template/SSR injection xavfi tekshirilganmi?

## 4. Web-specific
- [ ] CSRF himoyasi (token yoki SameSite) mutatsion so'rovlarda bormi?
- [ ] Security headers: CSP, X-Content-Type-Options, Referrer-Policy?
- [ ] CORS faqat kerakli originlarga ochiqmi?
- [ ] Open redirect yo'qmi?

## 5. Secrets & Config
- [ ] Sirlar `.env` da, repoga commit qilinmaganmi (`.gitignore`)?
- [ ] Client bundlega sir/maxfiy kalit tushib qolmaganmi?
- [ ] Xatolik xabarlari stack-trace/sirlarni oshkor qilmaydimi?

## 6. Dependencies
- [ ] Ma'lum zaifliklar bormi (`npm audit` / lockfile)?
- [ ] Ishlatilmaydigan/shubhali paketlar yo'qmi?

> Merge gate: **CRITICAL/HIGH** topilma bo'lsa — ship to'xtaydi.
