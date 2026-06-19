from django.urls import path

from .views import AdminAboutView, PublicAboutView

urlpatterns = [
    path("about/", PublicAboutView.as_view(), name="about-public"),
    path("admin/about/", AdminAboutView.as_view(), name="about-admin"),
]
