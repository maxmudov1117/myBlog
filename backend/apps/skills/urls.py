from django.urls import include, path
from rest_framework.routers import DefaultRouter

from .views import AdminSkillViewSet, PublicSkillListView

router = DefaultRouter()
router.register("admin/skills", AdminSkillViewSet, basename="admin-skills")

urlpatterns = [
    path("skills/", PublicSkillListView.as_view(), name="skills-public"),
    path("", include(router.urls)),
]
