from django.db import models


class TimeStampedModel(models.Model):
    """created_at / updated_at maydonlarini beruvchi abstrakt baza model."""

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        abstract = True
