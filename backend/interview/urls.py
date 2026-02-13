from django.urls import path
from .views import PersonaListView, InterviewSessionListCreateView, InterviewChatView, InterviewEndView

urlpatterns = [
    path('personas/', PersonaListView.as_view(), name='persona_list'),
    path('sessions/', InterviewSessionListCreateView.as_view(), name='interview_session_list'),
    path('sessions/<int:session_id>/chat/', InterviewChatView.as_view(), name='interview_chat'),
    path('sessions/<int:session_id>/end/', InterviewEndView.as_view(), name='interview_end'),
]
