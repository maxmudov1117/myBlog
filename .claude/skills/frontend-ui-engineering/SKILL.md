---
name: frontend-ui-engineering
description: UI komponent va sahifa qurish uslubi — tuzilma, holat, accessibility, performance.
             Use when building or changing UI, components, pages, layout, or styles.
---

# Frontend / UI Engineering

## Overview
Blog UI'sini qurish uslubi. `frontend` agenti shu skillga tayanadi.

## Komponent prinsiplari
- **Kichik, bir maqsadli** komponentlar; prop interfeysi aniq va minimal.
- Server vs client chegarasini hurmat qil (ma'lumot serverda olinadi, interaktivlik clientda).
- Holatni iloji boricha pastda ushla; global holatni ortiqcha qilma.
- Data layer ↔ UI ajratilgan (CLAUDE.md qatlam qoidasi).

## Accessibility (a11y) — majburiy
- Semantik HTML (`<article>`, `<nav>`, `<button>` — `div` emas).
- Har interaktiv elementga nom/label; klaviatura bilan ishlay olish.
- Rang kontrasti; fokus ko'rinishi; rasmlarda `alt`.
- Forma: label ↔ input bog'lanishi, xato xabarlari aria bilan.

## Blog'ga xos
- Maqola sahifasi: o'qish tezligi, tipografiya, kod-blok, rasm `loading="lazy"`.
- Ro'yxat/pagination yoki cheksiz scroll — SEO uchun SSR/SSG afzal.
- Meta teglar / Open Graph / structured data (maqola).

## Performance
- Keraksiz qayta-renderdan qoch (memo, barqaror proplar).
- Rasm optimizatsiyasi, kod bo'lish (code-split), bundle hajmiga e'tibor.
- Asosiy kontent SSR/SSG; faqat zarur joyda client JS.

## Tekshiruv
- Responsiv (mobil → desktop), dark/light (agar bor bo'lsa), a11y, performance.
