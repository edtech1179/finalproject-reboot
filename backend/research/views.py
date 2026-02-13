from rest_framework import viewsets, status
from rest_framework.response import Response
from rest_framework.decorators import action
from rest_framework.permissions import IsAuthenticated, IsAdminUser
from .models import ResearchLog, Survey, SurveyResponse, AIIntervention
from .serializers import ResearchLogSerializer, SurveySerializer, SurveyResponseSerializer, AIInterventionSerializer

class ResearchLogViewSet(viewsets.ModelViewSet):
    """
    API endpoint that allows research logs to be created.
    """
    queryset = ResearchLog.objects.all()
    serializer_class = ResearchLogSerializer
    permission_classes = [IsAuthenticated]

    def perform_create(self, serializer):
        serializer.save(user=self.request.user)

    @action(detail=False, methods=['post'])
    def batch_log(self, request):
        """Allow batch logging of events to reduce API calls from frontend"""
        logs = request.data.get('logs', [])
        saved_logs = []
        for log_data in logs:
            serializer = self.get_serializer(data=log_data)
            if serializer.is_valid():
                serializer.save(user=request.user)
                saved_logs.append(serializer.data)
            else:
                # Log error but continue processing other logs? 
                # For research data, better to capture what we can.
                pass 
        return Response({'count': len(saved_logs)}, status=status.HTTP_201_CREATED)

class SurveyViewSet(viewsets.ReadOnlyModelViewSet):
    """
    API endpoint that allows surveys to be viewed.
    """
    queryset = Survey.objects.filter(is_active=True)
    serializer_class = SurveySerializer
    permission_classes = [IsAuthenticated]

    @action(detail=True, methods=['post'])
    def submit(self, request, pk=None):
        survey = self.get_object()
        serializer = SurveyResponseSerializer(data={
            'survey': survey.id,
            'answers': request.data.get('answers')
        })
        if serializer.is_valid():
            serializer.save(user=request.user)
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

class ResearcherDashboardViewSet(viewsets.ViewSet):
    """
    API endpoint for aggregated research data.
    Only accessible by Admin/Staff.
    """
    permission_classes = [IsAdminUser]

    @action(detail=False, methods=['get'])
    def overview(self, request):
        total_logs = ResearchLog.objects.count()
        total_surveys = SurveyResponse.objects.count()
        recent_logs = ResearchLogSerializer(ResearchLog.objects.order_by('-timestamp')[:5], many=True).data
        
        return Response({
            'total_logs': total_logs,
            'total_surveys': total_surveys,
            'recent_logs': recent_logs
        })
