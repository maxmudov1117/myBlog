# Testing Patterns (web-blog)

`qa` agenti va `/test` komandasi shu naqshlarga tayanadi.

## Test piramidasi
1. **Unit** — sof funksiyalar, util, validatsiya sxemalari. Tez, ko'p.
2. **Integration** — API route ↔ DB, data layer. O'rtacha.
3. **E2E** — kritik foydalanuvchi yo'llari (maqola yaratish, login, izoh). Kam, qimmat.

## Nimani test qilish kerak
- Har feature uchun: **happy path + kamida 1 edge + 1 xato holati**.
- Chegara qiymatlar: bo'sh, juda uzun, unicode/emoji, null/undefined.
- Avtorizatsiya: ruxsatsiz foydalanuvchi himoyalangan amalni qila olmasin.
- Idempotentlik: takroriy submit dublikat yaratmasin.

## Sifat mezonlari
- Testlar deterministik (vaqt/random/network mock qilingan).
- Bitta test = bitta xulq; nom "nima kutilayotgani"ni aytadi.
- Yangi bug topilsa — avval uni ushlovchi **regression test**, keyin fix (TDD).

## Frontend
- Komponent: render + interaksiya + accessibility (rol/label) tekshiruvi.
- Snapshot'larni o'ylab ishlat (mo'rt bo'lmasin).

## Coverage
- Maqsad: kritik logika 100% yaqin; jami uchun raqamdan ko'ra **muhim yo'llar qamrovi** muhim.
- Qoplanmagan kritik shox bo'lsa — `qa` buni topilma sifatida belgilaydi.
