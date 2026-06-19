from rest_framework import serializers

from .models import Skill


class SkillSerializer(serializers.ModelSerializer):
    class Meta:
        model = Skill
        fields = [
            "id",
            "name",
            "icon",
            "level",
            "category",
            "created_at",
            "updated_at",
        ]
        read_only_fields = ["id", "created_at", "updated_at"]

    def validate_level(self, value):
        if not 0 <= value <= 100:
            raise serializers.ValidationError("Level 0–100 oralig'ida bo'lishi kerak.")
        return value
