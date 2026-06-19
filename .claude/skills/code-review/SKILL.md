---
name: code-review
description: Kod-review uslubi — to'g'rilik, soddalik, qayta-ishlatish, samaradorlik.
             Use before merging changes or when asked to review a diff/PR.
---

# Code Review

## Overview
O'zgarishlarni merge oldidan ko'rib chiqish uslubi. Maqsad: **to'g'rilik xatolari** va
**tozalash imkoniyatlari** (reuse / soddalik / samaradorlik / altitude).

## Tartib
1. Diff/o'zgargan fayllarni ko'r (faqat o'zgargan qismga e'tibor — shovqinni kamaytir).
2. Quyidagi o'lchovlar bo'yicha tekshir.
3. Topilmani belgila: `fayl:satr — [issue/cleanup] — nega — taklif`.

## O'lchovlar
**To'g'rilik (bug)**
- Chegara holatlari, null/undefined, off-by-one, async/await yetishmovchiligi.
- Xato boshqaruvi: yutilgan xatolar, noto'g'ri turlar.
- Race / holat oqishi (state).

**Sifat (cleanup)**
- Takror kod → mavjud util/komponentni qayta ishlat (DRY).
- Ortiqcha murakkablik → soddalashtirish.
- Noto'g'ri abstraksiya darajasi (altitude) — juda past/yuqori.
- Samaradorlik: keraksiz qayta-render, N+1 so'rov, og'ir sikllar.

## Qoidalar
- Faqat o'zgargan kodga taalluqli topilmalarni ber.
- Past ishonchli ("balki") topilmalarni alohida belgila.
- Stil/format — agar linter qoplasa — qayd qilma.

## Bog'lanish
- `/review` komandasi yoki `qa`/`security` agentlari shu skillni yuklaydi.
