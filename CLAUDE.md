# Bekmurod Portfolio — Loyiha qoidalari (CLAUDE.md)

Shaxsiy portfolio web-sayti: profil, ko'nikmalar, loyihalar, kontakt + admin dashboard
(egasi kodga tegmasdan kontentni boshqaradi).

## Stack (yakuniy)
- **Backend:** Django 5.2 + Django REST Framework, **SQLite3**, JWT auth (simplejwt), BCrypt parol-hash.
  - Docker YO'Q — oddiy `python manage.py runserver` bilan ishlaydi.
  - API prefiksi: `/api/v1/`. Media/static fayllar `MEDIA_ROOT`/`STATIC_ROOT`.
- **Frontend:** Next.js 16 + React 19 + TypeScript + Tailwind CSS 4 (App Router, `src/`), backend API'ni iste'mol qiladi.
  - ⚠️ Next.js 16 breaking: `params`/`searchParams` **async** (Promise — `await` qiling). `frontend/AGENTS.md` `node_modules/next/dist/docs/` ni o'qishni talab qiladi.
  - Public sahifalar `force-dynamic` (SSR) — admin o'zgarishlari darhol aks etadi.
  - Port to'qnashuvi: 8000 band bo'lsa (cheko loyihasi) backendni 8001'da ishga tushirib, `frontend/.env.local` ni moslang.

## Papka tuzilishi
```
blog/
  .claude/          # multi-agent setup (umumiy)
  backend/          # Django API
    config/         # settings, urls, wsgi/asgi
    apps/           # accounts, about, skills, projects, contacts, settings, common
    .venv/          # virtual env (git-ignore)
    manage.py  requirements.txt  db.sqlite3
  frontend/         # Next.js (hali yo'q)
```

## Backend apps (spec 10-bo'lim)
- `common` — TimeStampedModel, pagination, permissions, dashboard stats.
- `accounts` — JWT auth (login/refresh), Django built-in User.
- `about` — About (singleton): title, subtitle, bio, profile_image, resume.
- `skills` — Skill: name, icon, level (0–100), category.
- `projects` — Technology, Project (slug, status, featured), ProjectImage (gallery), M2M technologies.
- `contacts` — ContactMessage: status NEW/READ/CONTACTED/CLOSED, rate-limited POST.
- `settings` — SiteSetting (singleton) + SocialLink.

## API qatlamlari
- **Public** (`AllowAny`, read-only): `GET /about`, `/skills`, `/projects`, `/projects/{slug}`, `/social-links`, `/settings`; `POST /contact`.
- **Admin** (`IsAuthenticated`, JWT): `/auth/login`, `/auth/refresh`, `/admin/dashboard`, `/admin/{about,skills,projects,messages,social-links,settings}`.

## Qoidalar
- Sirlar `.env` da (`python-dotenv`), repoga commit qilinmaydi.
- Validatsiya serializerlarda; ORM orqali (SQLi yo'q); contact + login throttling.
- Public endpointlarda faqat `Published` loyihalar ko'rinadi.
- Til: promptlar/muloqot/hujjat **o'zbekcha**; kod/identifikator/commit **inglizcha**.

## Ishlash tartibi
- Kichik task → to'g'ridan-to'g'ri. Feature → `/feature` (orchestrator pipeline).
- Tafsilot: `.claude/references/orchestration-patterns.md`, `.claude/references/security-checklist.md`.
