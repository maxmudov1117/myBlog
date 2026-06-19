from django.urls import include, path
from rest_framework.routers import DefaultRouter

from .views import AdminContactViewSet, PublicContactCreateView

router = DefaultRouter()
router.register("admin/messages", AdminContactViewSet, basename="admin-messages")

urlpatterns = [
    path("contact/", PublicContactCreateView.as_view(), name="contact-public"),
    path("", include(router.urls)),
]
