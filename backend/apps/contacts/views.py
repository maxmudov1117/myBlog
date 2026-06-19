from rest_framework import generics, mixins, viewsets
from rest_framework.permissions import AllowAny, IsAuthenticated
from rest_framework.response import Response

from .models import ContactMessage
from .serializers import ContactAdminSerializer, ContactCreateSerializer


class PublicContactCreateView(generics.CreateAPIView):
    """POST /api/v1/contact — visitor xabar yuboradi (rate-limited)."""

    serializer_class = ContactCreateSerializer
    permission_classes = [AllowAny]
    throttle_scope = "contact"

    def create(self, request, *args, **kwargs):
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        self.perform_create(serializer)
        return Response(
            {"detail": "Xabaringiz yuborildi. Tez orada bog'lanamiz!", "id": serializer.data["id"]},
            status=201,
        )


class AdminContactViewSet(
    mixins.ListModelMixin,
    mixins.RetrieveModelMixin,
    mixins.UpdateModelMixin,
    mixins.DestroyModelMixin,
    viewsets.GenericViewSet,
):
    """/api/v1/admin/messages — ko'rish, status yangilash (PATCH), o'chirish."""

    queryset = ContactMessage.objects.all()
    serializer_class = ContactAdminSerializer
    permission_classes = [IsAuthenticated]
    http_method_names = ["get", "patch", "delete", "head", "options"]

    def get_queryset(self):
        qs = ContactMessage.objects.all()
        status_param = self.request.query_params.get("status")
        if status_param:
            qs = qs.filter(status=status_param)
        return qs

    def retrieve(self, request, *args, **kwargs):
        """Ochilganda NEW → READ ga avtomatik o'tadi."""
        instance = self.get_object()
        if instance.status == ContactMessage.Status.NEW:
            instance.status = ContactMessage.Status.READ
            instance.save(update_fields=["status", "updated_at"])
        serializer = self.get_serializer(instance)
        return Response(serializer.data)
