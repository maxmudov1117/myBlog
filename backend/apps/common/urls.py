from django.urls import path

from .views import DashboardStatsView

urlpatterns = [
    path("admin/dashboard/", DashboardStatsView.as_view(), name="admin-dashboard"),
]
