from django.urls import path
from .views import LectureChecklistView, InstructorConceptView

urlpatterns = [
    path('<int:lecture_id>/checklist/', LectureChecklistView.as_view(), name='lecture-checklist'),
    path('instructor/concepts/', InstructorConceptView.as_view(), name='instructor-concepts'),
]
