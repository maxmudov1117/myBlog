from rest_framework.permissions import AllowAny
from rest_framework_simplejwt.views import TokenObtainPairView, TokenRefreshView

from .serializers import LoginSerializer


class LoginView(TokenObtainPairView):
    """POST /api/v1/auth/login — access + refresh token qaytaradi."""

    serializer_class = LoginSerializer
    permission_classes = [AllowAny]
    throttle_scope = "login"


class RefreshView(TokenRefreshView):
    """POST /api/v1/auth/refresh — yangi access token."""

    permission_classes = [AllowAny]
    throttle_scope = "login"
