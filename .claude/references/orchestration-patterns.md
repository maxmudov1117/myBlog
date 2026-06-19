# Orchestration Patterns

`orchestrator` agenti pipeline'ni boshqarishda shu qoidalarga amal qiladi.

## Soddalik gate (eng muhim qoida)
Avval task murakkabligini bahola. **Butun pipeline har taskka shart emas.**

| Murakkablik | Yo'l |
|-------------|------|
| Trivial (1 fayl, typo, kichik tuzatish) | To'g'ridan-to'g'ri bajar, agent chaqirma |
| Kichik (lokalizatsiyalangan o'zgarish) | research (yengil) → developer → qa |
| Feature (bir necha fayl/qatlam) | to'liq pipeline (quyida) |
| Yirik/noaniq scope | `system-designer` gate → bo'lib tashlash |

## To'liq pipeline (feature uchun)
```
1. research        — kod bazasini o'rgan (read-only), kontekst yig'
2. plan            — aniq bosqichli reja (kod yozmaydi)
2.5 system-designer — scope/murakkablik gate (kerak bo'lsa)
3. developer       — rejani kodga aylantir (+ frontend domeni)
4. security | qa | sre  — PARALLEL fan-out (bitta xabarda chaqir!)
5. merge gate      — CRITICAL/HIGH topilma bormi? bor → 6, yo'q → 7
6. fix-developer   — topilmalarni tuzat → 4 ga qayt (re-verify)
7. tech-writer     — hujjat/CHANGELOG yangila
```

## Parallel fan-out
- 4-bosqichdagi `security`, `qa`, `sre` **bitta javobda** (bir nechta Agent chaqiruvi) ishga tushiriladi — tezlik uchun.
- Ular read-only; bir-biriga halaqit bermaydi.

## Merge gate
- CRITICAL yoki HIGH topilma bo'lsa — ship BLOKLANADI, `fix-developer` ga o'tadi.
- Faqat MEDIUM/LOW qolsa — qayd etiladi, lekin ship davom etishi mumkin (qaror foydalanuvchiniki).

## Qaytish sikli
- fix-developer tuzatgach, tegishli tekshiruvchi(lar) **qayta** chaqiriladi (regression yo'qligini tasdiqlash).

## Prinsiplar
- Orchestrator o'zi kod yozmaydi — faqat boshqaradi va sintez qiladi.
- Har agentga aniq, tor topshiriq ber; natijani keyingisiga uzat.
- Ortiqcha bosqichni o'tkazib yubor (YAGNI).
