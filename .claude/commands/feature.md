---
description: To'liq feature pipeline'ini ishga tushiradi (research → plan → dev → audit → fix → docs).
---

`orchestrator` agentini quyidagi feature uchun ishga tushir:

**Task:** $ARGUMENTS

Qadamlar:
1. Avval `.claude/references/orchestration-patterns.md` dagi **soddalik gate**ni qo'lla — agar task trivial/kichik bo'lsa, to'liq pipeline o'rniga qisqa yo'ldan bor va nega shunday qilganingni ayt.
2. Feature bo'lsa: research → plan → (kerak bo'lsa system-designer) → developer (+frontend) → **parallel** security/qa/sre → merge gate → fix-developer (kerak bo'lsa, so'ng qayta-audit) → tech-writer.
3. Oxirida qisqa yakuniy hisobot ber: nima qilindi, qaysi bosqichlar o'tkazib yuborildi, qolgan riska/TODO.
