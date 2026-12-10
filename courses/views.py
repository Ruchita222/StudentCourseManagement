
from rest_framework import viewsets
from rest_framework.permissions import BasePermission, IsAuthenticated

from .models import Course
from .serializers import CourseSerializer


class AdminOrReadOnly(BasePermission):

    def has_permission(self, request, view):
        if not request.user or not request.user.is_authenticated:
            return False

        return request.user.is_staff or request.method in (
            'GET', 'HEAD', 'OPTIONS'
        )


class CourseViewSet(viewsets.ModelViewSet):
    queryset = Course.objects.all()
    serializer_class = CourseSerializer
    permission_classes = [IsAuthenticated, AdminOrReadOnly]
