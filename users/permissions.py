from rest_framework.permissions import BasePermission


class IsModer(BasePermission):
    """Доступ только для участников группы moderators."""

    def has_permission(self, request, view):
        return request.user.groups.filter(name="moderators").exists()

    def has_object_permission(self, request, view, obj):
        return request.user.groups.filter(name="moderators").exists()