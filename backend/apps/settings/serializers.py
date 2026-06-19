from rest_framework import serializers

from .models import SiteSetting, SocialLink


class SiteSettingSerializer(serializers.ModelSerializer):
    class Meta:
        model = SiteSetting
        fields = ["id", "site_name", "logo", "favicon", "seo_title", "seo_description"]
        read_only_fields = ["id"]


class SocialLinkSerializer(serializers.ModelSerializer):
    class Meta:
        model = SocialLink
        fields = ["id", "platform", "url", "icon"]
        read_only_fields = ["id"]
