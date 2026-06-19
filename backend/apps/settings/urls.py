from django.urls import include, path
from rest_framework.routers import DefaultRouter

from .views import (
    AdminSettingsView,
    AdminSocialLinkViewSet,
    PublicSettingsView,
    PublicSocialLinkListView,
)

router = DefaultRouter()
router.register("admin/social-links", AdminSocialLinkViewSet, basename="admin-social-links")

urlpatterns = [
    path("settings/", PublicSettingsView.as_view(), name="settings-public"),
    path("social-links/", PublicSocialLinkListView.as_view(), name="social-links-public"),
    path("admin/settings/", AdminSettingsView.as_view(), name="settings-admin"),
    path("", include(router.urls)),
]
