from django.urls import path
from .views import CurriculumDetailView, CompleteLectureView, CurriculumItemDetailView, GetCurriculumItemByLectureView

urlpatterns = [
    path('', CurriculumDetailView.as_view(), name='curriculum-detail'),
    path('items/<int:pk>/', CurriculumItemDetailView.as_view(), name='curriculum-item-detail'),
    path('items/by-lecture/<int:lecture_id>/', GetCurriculumItemByLectureView.as_view(), name='curriculum-item-by-lecture'),
    path('items/<int:item_id>/complete/', CompleteLectureView.as_view(), name='complete-lecture'),
]
