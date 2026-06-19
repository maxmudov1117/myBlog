# Bekmurod Portfolio — Backend (Django 5.2 + DRF)

Shaxsiy portfolio sayti uchun REST API. **SQLite3**, **JWT auth**, **BCrypt** parol-hash.
Docker yo'q — oddiy `runserver` bilan ishlaydi.

## O'rnatish

```bash
cd backend
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
cp .env.example .env          # SECRET_KEY ni o'zgartiring
.venv/bin/python manage.py migrate
.venv/bin/python manage.py seed_demo   # admin + demo ma'lumot (ixtiyoriy)
.venv/bin/python manage.py runserver
```

Demo admin (seed_demo dan): **admin / Admin12345** — birinchi ishdan keyin o'zgartiring.
O'z superuser'ingiz: `python manage.py createsuperuser`.

API ildizi: `http://127.0.0.1:8000/api/v1/`
Django admin: `http://127.0.0.1:8000/django-admin/`

## Endpointlar

### Public (token kerak emas)
| Metod | URL | Tavsif |
|-------|-----|--------|
| GET  | `/api/v1/about/` | Profil ma'lumoti |
| GET  | `/api/v1/skills/` | Ko'nikmalar (`?category=Backend`) |
| GET  | `/api/v1/projects/` | Loyihalar (faqat Published, `?featured=true`) |
| GET  | `/api/v1/projects/{slug}/` | Loyiha tafsiloti + galereya |
| GET  | `/api/v1/social-links/` | Ijtimoiy havolalar |
| GET  | `/api/v1/settings/` | Sayt sozlamalari (SEO) |
| POST | `/api/v1/contact/` | Xabar yuborish (rate-limit 10/soat) |

### Auth
| Metod | URL | Tavsif |
|-------|-----|--------|
| POST | `/api/v1/auth/login/` | `{username,password}` → `access`,`refresh`,`user` |
| POST | `/api/v1/auth/refresh/` | `{refresh}` → yangi `access` |

So'rovlarda: `Authorization: Bearer <access>`

### Admin (JWT kerak)
| Metod | URL |
|-------|-----|
| GET | `/api/v1/admin/dashboard/` |
| GET/PUT/PATCH | `/api/v1/admin/about/` |
| CRUD | `/api/v1/admin/skills/` |
| CRUD | `/api/v1/admin/projects/` , `/api/v1/admin/technologies/` , `/api/v1/admin/project-images/` |
| GET/PATCH/DELETE | `/api/v1/admin/messages/` (PATCH `{status}`) |
| CRUD | `/api/v1/admin/social-links/` |
| GET/PUT/PATCH | `/api/v1/admin/settings/` |

## Tuzilma
```
backend/
  config/        # settings, urls, wsgi/asgi
  apps/
    common/      # TimeStampedModel, pagination, permissions, dashboard, seed_demo
    accounts/    # JWT login/refresh
    about/  skills/  projects/  contacts/  settings/
  media/         # yuklangan rasm/fayllar (git-ignore)
  db.sqlite3     # SQLite (git-ignore)
```

## Xavfsizlik
- JWT (simplejwt) + BCrypt (`bcrypt_sha256`) parol-hash.
- DRF throttling: contact `10/soat`, login `10/daqiqa`.
- CORS faqat `CORS_ALLOWED_ORIGINS` originlariga.
- Public endpointlar read-only; mutatsiya faqat autentifikatsiyadan keyin.
- `DEBUG=False` da HSTS/secure-cookie/SSL-redirect avtomatik yoqiladi.

## Eslatma
Visitor tracking (dashboard `visitors`) hozircha `0` — v2 da qo'shiladi (spec 12-bo'lim).
