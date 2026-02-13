from django.urls import path
from .views import UserSkillListView, ResumeListCreateView, StartupItemListCreateView

urlpatterns = [
    path('skills/', UserSkillListView.as_view(), name='user_skill_list'),
    path('resumes/', ResumeListCreateView.as_view(), name='resume_list'),
    path('startup-items/', StartupItemListCreateView.as_view(), name='startup_item_list'),
]
