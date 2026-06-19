from rest_framework import generics, viewsets
from rest_framework.permissions import AllowAny, IsAuthenticated

from .models import SiteSetting, SocialLink
from .serializers import SiteSettingSerializer, SocialLinkSerializer


class PublicSettingsView(generics.RetrieveAPIView):
    """GET /api/v1/settings — public sayt sozlamalari."""

    serializer_class = SiteSettingSerializer
    permission_classes = [AllowAny]

    def get_object(self):
        return SiteSetting.get_solo()


class AdminSettingsView(generics.RetrieveUpdateAPIView):
    """GET/PUT/PATCH /api/v1/admin/settings."""

    serializer_class = SiteSettingSerializer
    permission_classes = [IsAuthenticated]

    def get_object(self):
        return SiteSetting.get_solo()


class PublicSocialLinkListView(generics.ListAPIView):
    """GET /api/v1/social-links."""

    queryset = SocialLink.objects.all()
    serializer_class = SocialLinkSerializer
    permission_classes = [AllowAny]
    pagination_class = None


class AdminSocialLinkViewSet(viewsets.ModelViewSet):
    """CRUD /api/v1/admin/social-links."""

    queryset = SocialLink.objects.all()
    serializer_class = SocialLinkSerializer
    permission_classes = [IsAuthenticated]
