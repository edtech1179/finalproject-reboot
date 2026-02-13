from django.urls import path
from django.shortcuts import get_object_or_404

from .views import SignupView, LoginView, MeView, AttendanceView, AdminStatsView, InstructorDashboardView, StudentDetailView

urlpatterns = [
    path('signup/', SignupView.as_view(), name='signup'),
    path('login/', LoginView.as_view(), name='login'),
    path('me/', MeView.as_view(), name='me'),
    path('attendance/', AttendanceView.as_view(), name='attendance'),
    path('admin/stats/', AdminStatsView.as_view(), name='admin-stats'),
    path('instructor/dashboard/', InstructorDashboardView.as_view(), name='instructor-dashboard'),
    path('instructor/student/<int:student_id>/', StudentDetailView.as_view(), name='student-detail'),
]
