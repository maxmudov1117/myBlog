from rest_framework import generics, viewsets
from rest_framework.permissions import AllowAny, IsAuthenticated

from .models import Project, ProjectImage, Technology
from .serializers import (
    AdminProjectSerializer,
    ProjectDetailSerializer,
    ProjectImageSerializer,
    ProjectListSerializer,
    TechnologySerializer,
)


class PublicProjectListView(generics.ListAPIView):
    """GET /api/v1/projects — faqat Published, ixtiyoriy ?featured=true filtri."""

    serializer_class = ProjectListSerializer
    permission_classes = [AllowAny]

    def get_queryset(self):
        qs = Project.objects.filter(
            status=Project.Status.PUBLISHED
        ).prefetch_related("technologies")
        featured = self.request.query_params.get("featured")
        if featured in {"true", "1"}:
            qs = qs.filter(featured=True)
        return qs


class PublicProjectDetailView(generics.RetrieveAPIView):
    """GET /api/v1/projects/{slug} — faqat Published."""

    serializer_class = ProjectDetailSerializer
    permission_classes = [AllowAny]
    lookup_field = "slug"

    def get_queryset(self):
        return Project.objects.filter(
            status=Project.Status.PUBLISHED
        ).prefetch_related("technologies", "gallery")


class AdminProjectViewSet(viewsets.ModelViewSet):
    """CRUD /api/v1/admin/projects — barcha statuslar."""

    queryset = Project.objects.all().prefetch_related("technologies", "gallery")
    serializer_class = AdminProjectSerializer
    permission_classes = [IsAuthenticated]
    lookup_field = "pk"


class AdminTechnologyViewSet(viewsets.ModelViewSet):
    """CRUD /api/v1/admin/technologies."""

    queryset = Technology.objects.all()
    serializer_class = TechnologySerializer
    permission_classes = [IsAuthenticated]


class AdminProjectImageViewSet(viewsets.ModelViewSet):
    """CRUD /api/v1/admin/project-images — galereya rasmlari."""

    queryset = ProjectImage.objects.all()
    serializer_class = ProjectImageSerializer
    permission_classes = [IsAuthenticated]
