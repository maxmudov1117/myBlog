---
description: Ship oldidan go/no-go gate — security/qa/sre ni parallel ishga tushiradi.
---

Hozirgi o'zgarishlar uchun **go / no-go** qarorini chiqar.

**Kontekst:** $ARGUMENTS

Qadamlar:
1. `security`, `qa`, `sre` agentlarini **bitta javobda** (parallel) ishga tushir.
2. Topilmalarni yig'ib, severity bo'yicha jadvalla.
3. **Merge gate:** CRITICAL yoki HIGH bo'lsa → **NO-GO**, `fix-developer` ga uzatishni tavsiya qil. Faqat MEDIUM/LOW bo'lsa → **GO** (qaror foydalanuvchiniki), riskalarni sanab ber.
4. Aniq xulosa: **GO** yoki **NO-GO** + sabab.
