"""
Demo ma'lumot + admin foydalanuvchi yaratadi.
Foydalanish:
    python manage.py seed_demo
    python manage.py seed_demo --admin-username admin --admin-password StrongPass123
"""
import os

from django.contrib.auth import get_user_model
from django.core.management.base import BaseCommand

from apps.about.models import About
from apps.contacts.models import ContactMessage
from apps.projects.models import Project, Technology
from apps.settings.models import SiteSetting, SocialLink
from apps.skills.models import Skill

User = get_user_model()


class Command(BaseCommand):
    help = "Demo ma'lumot va admin foydalanuvchi yaratadi"

    def add_arguments(self, parser):
        parser.add_argument("--admin-username", default=os.environ.get("ADMIN_USERNAME", "admin"))
        parser.add_argument("--admin-password", default=os.environ.get("ADMIN_PASSWORD", "Admin12345"))
        parser.add_argument("--admin-email", default=os.environ.get("ADMIN_EMAIL", "admin@example.com"))

    def handle(self, *args, **opts):
        # --- Admin ---
        username = opts["admin_username"]
        user, created = User.objects.get_or_create(
            username=username,
            defaults={"email": opts["admin_email"], "is_staff": True, "is_superuser": True},
        )
        if created:
            user.set_password(opts["admin_password"])
            user.save()
            self.stdout.write(self.style.SUCCESS(f"Admin yaratildi: {username} / {opts['admin_password']}"))
        else:
            self.stdout.write(f"Admin allaqachon mavjud: {username}")

        # --- About (singleton) ---
        about = About.get_solo()
        if not about.title:
            about.title = "Bekmurod"
            about.subtitle = "Backend Developer"
            about.bio = "Django va DRF bilan API quruvchi dasturchi."
            about.save()
            self.stdout.write(self.style.SUCCESS("About to'ldirildi"))

        # --- Site settings ---
        site = SiteSetting.get_solo()
        if not site.site_name:
            site.site_name = "Bekmurod Portfolio"
            site.seo_title = "Bekmurod — Backend Developer"
            site.seo_description = "Shaxsiy portfolio va loyihalar."
            site.save()

        # --- Skills ---
        if not Skill.objects.exists():
            Skill.objects.bulk_create([
                Skill(name="Python", icon="python", level=95, category=Skill.Category.BACKEND),
                Skill(name="Django", icon="django", level=90, category=Skill.Category.BACKEND),
                Skill(name="PostgreSQL", icon="postgresql", level=80, category=Skill.Category.DATABASE),
                Skill(name="React", icon="react", level=70, category=Skill.Category.FRONTEND),
            ])
            self.stdout.write(self.style.SUCCESS("Skills qo'shildi"))

        # --- Technologies + Project ---
        if not Project.objects.exists():
            py = Technology.objects.create(name="Python", icon="python")
            dj = Technology.objects.create(name="Django", icon="django")
            p = Project.objects.create(
                title="Portfolio API",
                short_description="DRF asosidagi portfolio backend.",
                content="To'liq REST API: about, skills, projects, contact, settings.",
                github_url="https://github.com/example/portfolio",
                featured=True,
                status=Project.Status.PUBLISHED,
            )
            p.technologies.add(py, dj)
            self.stdout.write(self.style.SUCCESS("Demo loyiha qo'shildi"))

        # --- Social links ---
        if not SocialLink.objects.exists():
            SocialLink.objects.bulk_create([
                SocialLink(platform="GitHub", url="https://github.com/example", icon="github"),
                SocialLink(platform="Telegram", url="https://t.me/example", icon="telegram"),
            ])

        # --- Contact message ---
        if not ContactMessage.objects.exists():
            ContactMessage.objects.create(
                first_name="John", last_name="Doe", phone="+998901234567",
                email="john@example.com", subject="Project Inquiry",
                message="Need a backend developer.",
            )

        self.stdout.write(self.style.SUCCESS("Demo seed tugadi."))
