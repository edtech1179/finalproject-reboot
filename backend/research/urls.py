from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import ResearchLogViewSet, SurveyViewSet, ResearcherDashboardViewSet

router = DefaultRouter()
router.register(r'logs', ResearchLogViewSet)
router.register(r'surveys', SurveyViewSet)
router.register(r'dashboard', ResearcherDashboardViewSet, basename='dashboard')

urlpatterns = [
    path('', include(router.urls)),
]
