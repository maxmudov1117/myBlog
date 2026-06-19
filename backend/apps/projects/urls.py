from django.urls import include, path
from rest_framework.routers import DefaultRouter

from .views import (
    AdminProjectImageViewSet,
    AdminProjectViewSet,
    AdminTechnologyViewSet,
    PublicProjectDetailView,
    PublicProjectListView,
)

router = DefaultRouter()
router.register("admin/projects", AdminProjectViewSet, basename="admin-projects")
router.register("admin/technologies", AdminTechnologyViewSet, basename="admin-technologies")
router.register("admin/project-images", AdminProjectImageViewSet, basename="admin-project-images")

urlpatterns = [
    path("projects/", PublicProjectListView.as_view(), name="projects-public"),
    path("projects/<slug:slug>/", PublicProjectDetailView.as_view(), name="project-detail-public"),
    path("", include(router.urls)),
]
