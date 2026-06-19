from rest_framework.permissions import BasePermission, SAFE_METHODS


class ReadOnly(BasePermission):
    """Faqat xavfsiz (GET/HEAD/OPTIONS) so'rovlarga ruxsat — public endpointlar uchun."""

    def has_permission(self, request, view):
        return request.method in SAFE_METHODS
