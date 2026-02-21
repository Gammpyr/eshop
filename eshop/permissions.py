from rest_framework import permissions


class IsStaffAndActive(permissions.BasePermission):
    """
    Проверяем, является ли пользователь администратором и активным
    """
    def has_permission(self, request, view):
        if request.user.is_staff and request.user.is_active:
            return True
        return False

