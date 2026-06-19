from rest_framework import serializers

from .models import Project, ProjectImage, Technology


class TechnologySerializer(serializers.ModelSerializer):
    class Meta:
        model = Technology
        fields = ["id", "name", "icon"]


class ProjectImageSerializer(serializers.ModelSerializer):
    class Meta:
        model = ProjectImage
        fields = ["id", "project", "image", "caption"]


class ProjectListSerializer(serializers.ModelSerializer):
    """Public ro'yxat — yengil."""

    technologies = TechnologySerializer(many=True, read_only=True)

    class Meta:
        model = Project
        fields = [
            "id",
            "title",
            "slug",
            "short_description",
            "cover_image",
            "github_url",
            "demo_url",
            "technologies",
            "featured",
            "status",
            "created_at",
        ]


class ProjectDetailSerializer(serializers.ModelSerializer):
    """Public detail — to'liq + galereya."""

    technologies = TechnologySerializer(many=True, read_only=True)
    gallery = ProjectImageSerializer(many=True, read_only=True)

    class Meta:
        model = Project
        fields = [
            "id",
            "title",
            "slug",
            "short_description",
            "content",
            "cover_image",
            "github_url",
            "demo_url",
            "technologies",
            "gallery",
            "featured",
            "status",
            "created_at",
            "updated_at",
        ]


class AdminProjectSerializer(serializers.ModelSerializer):
    """Admin CRUD — technologies PK ro'yxati bilan yoziladi, nested o'qiladi."""

    technologies = serializers.PrimaryKeyRelatedField(
        many=True, queryset=Technology.objects.all(), required=False
    )
    technologies_detail = TechnologySerializer(
        source="technologies", many=True, read_only=True
    )
    gallery = ProjectImageSerializer(many=True, read_only=True)

    class Meta:
        model = Project
        fields = [
            "id",
            "title",
            "slug",
            "short_description",
            "content",
            "cover_image",
            "github_url",
            "demo_url",
            "technologies",
            "technologies_detail",
            "gallery",
            "featured",
            "status",
            "created_at",
            "updated_at",
        ]
        read_only_fields = ["id", "created_at", "updated_at"]
        extra_kwargs = {"slug": {"required": False}}
