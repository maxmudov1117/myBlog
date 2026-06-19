from rest_framework import generics, viewsets
from rest_framework.permissions import AllowAny, IsAuthenticated

from .models import Skill
from .serializers import SkillSerializer


class PublicSkillListView(generics.ListAPIView):
    """GET /api/v1/skills — public ko'nikmalar ro'yxati."""

    serializer_class = SkillSerializer
    permission_classes = [AllowAny]
    pagination_class = None  # ko'nikmalar kam — to'liq ro'yxat

    def get_queryset(self):
        qs = Skill.objects.all()
        category = self.request.query_params.get("category")
        if category:
            qs = qs.filter(category=category)
        return qs


class AdminSkillViewSet(viewsets.ModelViewSet):
    """CRUD /api/v1/admin/skills."""

    queryset = Skill.objects.all()
    serializer_class = SkillSerializer
    permission_classes = [IsAuthenticated]
