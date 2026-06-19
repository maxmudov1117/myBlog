from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from rest_framework.views import APIView

from apps.contacts.models import ContactMessage
from apps.projects.models import Project
from apps.skills.models import Skill


class DashboardStatsView(APIView):
    """Admin dashboard statistikasi — GET /api/v1/admin/dashboard."""

    permission_classes = [IsAuthenticated]

    def get(self, request):
        return Response(
            {
                "total_projects": Project.objects.count(),
                "published_projects": Project.objects.filter(
                    status=Project.Status.PUBLISHED
                ).count(),
                "messages": ContactMessage.objects.count(),
                "unread_messages": ContactMessage.objects.filter(
                    status=ContactMessage.Status.NEW
                ).count(),
                "skills": Skill.objects.count(),
                # Visitor tracking v2 da qo'shiladi (spec 12-bo'lim) — hozircha 0.
                "visitors": 0,
            }
        )
