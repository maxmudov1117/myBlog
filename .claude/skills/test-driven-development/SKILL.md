---
name: test-driven-development
description: TDD uslubi — avval test, keyin kod. Use when adding new logic, fixing a bug,
             or when a change must be verified. Pairs with qa agent.
---

# Test-Driven Development

## Overview
Yangi logika yoki bug-fix uchun "avval test" uslubi. Manba naqshlar:
`.claude/references/testing-patterns.md`.

## Red → Green → Refactor
1. **Red** — kutilgan xulqni ifodalovchi test yoz; u **yiqilishi** kerak (sababini ko'r).
2. **Green** — testni o'tkazadigan eng sodda kodni yoz.
3. **Refactor** — testlar yashil turganda kodni tozala.

## Bug-fix flow
1. Bugni qayta keltirib chiqaruvchi **regression test** yoz (yiqiladi).
2. Tuzat → test yashil.
3. Test repoda qoladi (qaytib kelmasin).

## Nimani qamrash
- Happy path + kamida 1 edge + 1 xato holati.
- Chegara: bo'sh / juda uzun / unicode / null.
- Avtorizatsiya va idempotentlik (mos bo'lsa).

## Sifat
- Deterministik (vaqt/random/network mock).
- Bitta test = bitta xulq; nom kutilgan natijani aytadi.
- Mo'rt snapshotlardan qoch.

## Komanda bilan bog'lanish
- `/test <task>` — shu skillni yuklab test qo'shadi/yangilaydi.
- `qa` agenti qamrovni va yetishmayotgan holatlarni tekshiradi.
