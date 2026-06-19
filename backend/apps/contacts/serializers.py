from rest_framework import serializers

from .models import ContactMessage


class ContactCreateSerializer(serializers.ModelSerializer):
    """Public POST — visitor xabar yuboradi."""

    class Meta:
        model = ContactMessage
        fields = [
            "id",
            "first_name",
            "last_name",
            "phone",
            "email",
            "subject",
            "message",
        ]
        read_only_fields = ["id"]
        extra_kwargs = {
            "first_name": {"required": True, "allow_blank": False},
            "last_name": {"required": True, "allow_blank": False},
            "phone": {"required": True, "allow_blank": False},
            "email": {"required": True},
            "subject": {"required": True, "allow_blank": False},
            "message": {"required": True, "allow_blank": False},
        }


class ContactAdminSerializer(serializers.ModelSerializer):
    """Admin — to'liq ko'rinish; faqat status yangilanadi."""

    class Meta:
        model = ContactMessage
        fields = [
            "id",
            "first_name",
            "last_name",
            "phone",
            "email",
            "subject",
            "message",
            "status",
            "created_at",
        ]
        read_only_fields = [
            "id",
            "first_name",
            "last_name",
            "phone",
            "email",
            "subject",
            "message",
            "created_at",
        ]
