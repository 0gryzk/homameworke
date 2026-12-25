from django.urls import path
from .views import StudentListAPIView, TeacherListAPIView

urlpatterns = [
    path('students/', StudentListAPIView.as_view()),
    path('teachers/', TeacherListAPIView.as_view()),
]