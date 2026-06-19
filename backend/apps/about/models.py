from django.db import models

from apps.common.models import TimeStampedModel


class About(TimeStampedModel):
    """Profil ma'lumoti — singleton (bitta yozuv kutiladi)."""

    title = models.CharField(max_length=200)
    subtitle = models.CharField(max_length=255, blank=True)
    bio = models.TextField(blank=True)
    profile_image = models.ImageField(upload_to="about/", blank=True, null=True)
    resume = models.FileField(upload_to="resume/", blank=True, null=True)

    class Meta:
        verbose_name = "About"
        verbose_name_plural = "About"

    def __str__(self):
        return self.title

    @classmethod
    def get_solo(cls):
        """Yagona About yozuvini qaytaradi (bo'lmasa bo'sh yaratadi)."""
        obj = cls.objects.first()
        if obj is None:
            obj = cls.objects.create(title="")
        return obj
