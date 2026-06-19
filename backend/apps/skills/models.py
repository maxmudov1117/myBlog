from django.core.validators import MaxValueValidator, MinValueValidator
from django.db import models

from apps.common.models import TimeStampedModel


class Skill(TimeStampedModel):
    class Category(models.TextChoices):
        BACKEND = "Backend", "Backend"
        FRONTEND = "Frontend", "Frontend"
        DATABASE = "Database", "Database"
        DEVOPS = "DevOps", "DevOps"
        TOOLS = "Tools", "Tools"

    name = models.CharField(max_length=100)
    icon = models.CharField(max_length=100, blank=True, help_text="Icon nomi yoki URL")
    level = models.PositiveSmallIntegerField(
        validators=[MinValueValidator(0), MaxValueValidator(100)],
        help_text="0–100 oralig'ida",
    )
    category = models.CharField(
        max_length=20, choices=Category.choices, default=Category.BACKEND
    )

    class Meta:
        ordering = ["category", "-level", "name"]

    def __str__(self):
        return f"{self.name} ({self.category})"
