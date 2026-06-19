from django.db import models


class SiteSetting(models.Model):
    """Sayt sozlamalari — singleton."""

    site_name = models.CharField(max_length=200, blank=True)
    logo = models.ImageField(upload_to="site/", blank=True, null=True)
    favicon = models.ImageField(upload_to="site/", blank=True, null=True)
    seo_title = models.CharField(max_length=200, blank=True)
    seo_description = models.TextField(blank=True)

    class Meta:
        verbose_name = "Site setting"
        verbose_name_plural = "Site settings"

    def __str__(self):
        return self.site_name or "Site settings"

    @classmethod
    def get_solo(cls):
        obj = cls.objects.first()
        if obj is None:
            obj = cls.objects.create()
        return obj


class SocialLink(models.Model):
    platform = models.CharField(max_length=50, help_text="GitHub, LinkedIn, Telegram, ...")
    url = models.URLField()
    icon = models.CharField(max_length=100, blank=True)

    class Meta:
        ordering = ["platform"]

    def __str__(self):
        return self.platform
