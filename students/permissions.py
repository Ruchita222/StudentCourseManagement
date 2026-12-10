
from rest_framework.permissions import BasePermission, SAFE_METHODS


class AdminOrStudentPermission(BasePermission):

    def has_permission(self, request, view):

        if not request.user or not request.user.is_authenticated:
            return False

        # Admin can perform all operations
        if request.user.is_staff:
            return True

        # Students can only view data
        return request.method in SAFE_METHODS

    def has_object_permission(self, request, view, obj):

        if request.user.is_staff:
            return True

        # Students can view only their own record
        return request.method in SAFE_METHODS and obj.user_id == request.user.id
