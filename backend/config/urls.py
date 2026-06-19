from django.conf import settings
from django.conf.urls.static import static
from django.contrib import admin
from django.urls import include, path

# /api/v1/ ostida public + admin endpointlar
api_v1 = [
    path("", include("apps.accounts.urls")),      # auth/login, auth/refresh
    path("", include("apps.common.urls")),        # admin/dashboard
    path("", include("apps.about.urls")),
    path("", include("apps.skills.urls")),
    path("", include("apps.projects.urls")),
    path("", include("apps.contacts.urls")),
    path("", include("apps.settings.urls")),
]

urlpatterns = [
    path("django-admin/", admin.site.urls),
    path("api/v1/", include(api_v1)),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
    urlpatterns += static(settings.STATIC_URL, document_root=settings.STATIC_ROOT)
