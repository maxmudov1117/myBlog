from django.core.validators import RegexValidator
from django.db import models

from apps.common.models import TimeStampedModel

phone_validator = RegexValidator(
    regex=r"^\+?[0-9\s\-()]{7,20}$",
    message="Telefon raqami noto'g'ri formatda.",
)


class ContactMessage(TimeStampedModel):
    class Status(models.TextChoices):
        NEW = "NEW", "New"
        READ = "READ", "Read"
        CONTACTED = "CONTACTED", "Contacted"
        CLOSED = "CLOSED", "Closed"

    first_name = models.CharField(max_length=100)
    last_name = models.CharField(max_length=100)
    phone = models.CharField(max_length=20, validators=[phone_validator])
    email = models.EmailField()
    subject = models.CharField(max_length=200)
    message = models.TextField()
    status = models.CharField(
        max_length=20, choices=Status.choices, default=Status.NEW
    )

    class Meta:
        ordering = ["-created_at"]

    def __str__(self):
        return f"{self.first_name} {self.last_name} — {self.subject}"
