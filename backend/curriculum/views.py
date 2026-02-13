from rest_framework import generics, status, permissions
from rest_framework.response import Response
from rest_framework.views import APIView
from django.shortcuts import get_object_or_404
from django.utils import timezone
from .models import Curriculum, CurriculumItem
from .serializers import CurriculumSerializer, CurriculumItemSerializer
from .utils import check_and_reroute

class CurriculumDetailView(generics.RetrieveAPIView):
    serializer_class = CurriculumSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_object(self):
        # Return the active curriculum for the user (mock: returns latest)
        return Curriculum.objects.filter(user=self.request.user).last()

class CurriculumItemDetailView(generics.RetrieveUpdateAPIView):
    serializer_class = CurriculumItemSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        return CurriculumItem.objects.filter(curriculum__user=self.request.user)

class GetCurriculumItemByLectureView(APIView):
    permission_classes = [permissions.IsAuthenticated]

    def get(self, request, lecture_id):
        item = get_object_or_404(CurriculumItem, curriculum__user=request.user, lecture_id=lecture_id)
        return Response({'id': item.id}, status=status.HTTP_200_OK)

class CompleteLectureView(APIView):
    permission_classes = [permissions.IsAuthenticated]

    def post(self, request, item_id):
        item = get_object_or_404(CurriculumItem, id=item_id, curriculum__user=request.user)
        item.is_completed = True
        item.completed_at = timezone.now()
        item.save()
        
        # Check for rerouting after completion
        was_rerouted = check_and_reroute(item.curriculum)
        
        return Response({
            "message": "Lecture completed",
            "rerouted": was_rerouted
        }, status=status.HTTP_200_OK)
