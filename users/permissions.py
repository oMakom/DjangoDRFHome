from rest_framework.permissions import BasePermission


class IsModer(BasePermission):
    """Доступ только для участников группы moderators."""

    def has_permission(self, request, view):
        return request.user.groups.filter(name="moderators").exists()

    def has_object_permission(self, request, view, obj):
        return request.user.groups.filter(name="moderators").exists()


class IsOwner(BasePermission):
    """Доступ только владельцу объекта."""

    message = "Вы не являетесь владельцем этого объекта."

    def has_permission(self, request, view):
        return bool(request.user and request.user.is_authenticated)

    def has_object_permission(self, request, view, obj):
        return obj == request.user or getattr(obj, "owner", None) == request.user
