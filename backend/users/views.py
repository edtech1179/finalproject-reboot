from rest_framework import generics, status, permissions
from rest_framework.response import Response
from rest_framework.authtoken.models import Token
from rest_framework.views import APIView
from django.contrib.auth import authenticate
from django.shortcuts import get_object_or_404

from django.utils import timezone
from django.db.models import Count, Avg
from datetime import timedelta
from .models import Attendance
from .serializers import UserSerializer, SignupSerializer
from lectures.models import QuizAttempt, Course, LectureChecklist
from django.contrib.auth import get_user_model

User = get_user_model()

class SignupView(generics.CreateAPIView):
    serializer_class = SignupSerializer
    permission_classes = [permissions.AllowAny]

    def create(self, request, *args, **kwargs):
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        user = serializer.save()
        token, created = Token.objects.get_or_create(user=user)
        return Response({
            "user": UserSerializer(user).data,
            "token": token.key
        }, status=status.HTTP_201_CREATED)

class LoginView(APIView):
    permission_classes = [permissions.AllowAny]

    def post(self, request):
        username = request.data.get("username")
        password = request.data.get("password")
        user = authenticate(username=username, password=password)
        if user:
            token, created = Token.objects.get_or_create(user=user)
            return Response({
                "user": UserSerializer(user).data,
                "token": token.key
            })
        return Response({"error": "Invalid credentials"}, status=status.HTTP_400_BAD_REQUEST)

class MeView(generics.RetrieveAPIView):
    serializer_class = UserSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_object(self):
        return self.request.user

class AttendanceView(APIView):
    permission_classes = [permissions.IsAuthenticated]

    def post(self, request):
        # Record attendance for today
        attendance, created = Attendance.objects.get_or_create(
            user=request.user,
            date=timezone.now().date(),
            defaults={'status': 'PRESENT'}
        )
        return Response({'status': 'recorded', 'date': attendance.date, 'created': created})

    def get(self, request):
        # Get list of attendance dates
        attendances = Attendance.objects.filter(user=request.user).values('date', 'status')
        return Response(attendances)

class AdminStatsView(APIView):
    permission_classes = [permissions.IsAdminUser]

    def get(self, request):
        # 1. Attendance Stats (Last 7 days)
        today = timezone.now().date()
        last_7_days = today - timedelta(days=6)
        
        attendance_data = Attendance.objects.filter(date__gte=last_7_days)\
            .values('date')\
            .annotate(count=Count('id'))\
            .order_by('date')

        # 2. Quiz Success Rate
        total_attempts = QuizAttempt.objects.count()
        passed_attempts = QuizAttempt.objects.filter(passed=True).count()
        pass_rate = (passed_attempts / total_attempts * 100) if total_attempts > 0 else 0
        
        avg_score = QuizAttempt.objects.aggregate(avg=Avg('score'))['avg'] or 0

        return Response({
            'attendance_7_days': list(attendance_data),
            'quiz_stats': {
                'total_attempts': total_attempts,
                'pass_rate': round(pass_rate, 1),
                'avg_score': round(avg_score, 1)
            }
        })

class InstructorDashboardView(APIView):
    permission_classes = [permissions.IsAuthenticated] # Should be IsInstructor but using IsAuthenticated for now

    def get(self, request):
        # 1. Courses managed by instructor (or all if admin)
        if request.user.is_staff:
            courses = Course.objects.all()
        else:
            courses = Course.objects.filter(created_by=request.user)
        
        course_data = [{'id': c.id, 'title': c.title, 'student_count': User.objects.filter(role='STUDENT').count()} for c in courses]

        # 2. Student List (Mocked: All students)
        students = User.objects.filter(role='STUDENT').values('id', 'username', 'nickname', 'email')

        return Response({
            'courses': course_data,
            'students': list(students)
        })

class StudentDetailView(APIView):
    permission_classes = [permissions.IsAuthenticated]

    def get(self, request, student_id):
        student = get_object_or_404(User, id=student_id)
        
        # 1. Attendance
        attendance_dates = Attendance.objects.filter(user=student).values_list('date', flat=True)
        
        # 2. Quiz Results
        quiz_attempts = QuizAttempt.objects.filter(user=student).select_related('quiz', 'quiz__lecture').values(
            'quiz__lecture__title', 'score', 'passed', 'attempted_at'
        )

        # 3. Weak Concepts (from Checklists)
        # Find checklists where some items are False
        checklists = LectureChecklist.objects.filter(user=student)
        weak_concepts = []
        for cl in checklists:
            for concept, understood in cl.checklist_data.items():
                if not understood:
                    weak_concepts.append({'lecture': cl.lecture.title, 'concept': concept})

        return Response({
            'student': {'id': student.id, 'username': student.username, 'nickname': student.nickname},
            'attendance': list(attendance_dates),
            'quiz_results': list(quiz_attempts),
            'weak_concepts': weak_concepts
        })
