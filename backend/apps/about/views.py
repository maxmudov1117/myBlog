from rest_framework import generics
from rest_framework.permissions import AllowAny, IsAuthenticated

from .models import About
from .serializers import AboutSerializer


class PublicAboutView(generics.RetrieveAPIView):
    """GET /api/v1/about — public profil ma'lumoti."""

    serializer_class = AboutSerializer
    permission_classes = [AllowAny]

    def get_object(self):
        return About.get_solo()


class AdminAboutView(generics.RetrieveUpdateAPIView):
    """GET/PUT/PATCH /api/v1/admin/about — egasi tahrirlaydi."""

    serializer_class = AboutSerializer
    permission_classes = [IsAuthenticated]

    def get_object(self):
        return About.get_solo()
