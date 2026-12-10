
from rest_framework import viewsets
from rest_framework.permissions import IsAuthenticated

from .models import Student
from .serializers import StudentSerializer
from .permissions import AdminOrStudentPermission


class StudentViewSet(viewsets.ModelViewSet):

    queryset = Student.objects.all()
    serializer_class = StudentSerializer

    permission_classes = [
        IsAuthenticated,
        AdminOrStudentPermission
    ]

    def get_queryset(self):

        queryset = Student.objects.select_related(
            'course', 'user'
        ).all()

        # Students can see only their own records
        if not self.request.user.is_staff:
            queryset = queryset.filter(
                user=self.request.user
            )

        # Filter students by course ID
        course_id = self.request.query_params.get('course')

        if course_id:
            queryset = queryset.filter(
                course_id=course_id
            )

        return queryset
