from rest_framework import serializers
from .models import ResearchLog, Survey, SurveyResponse, AIIntervention

class ResearchLogSerializer(serializers.ModelSerializer):
    class Meta:
        model = ResearchLog
        fields = ['id', 'user', 'event_type', 'event_data', 'timestamp']
        read_only_fields = ['user', 'timestamp'] # User comes from request, ID/Timestamp are auto

class SurveySerializer(serializers.ModelSerializer):
    class Meta:
        model = Survey
        fields = '__all__'

class SurveyResponseSerializer(serializers.ModelSerializer):
    class Meta:
        model = SurveyResponse
        fields = ['id', 'user', 'survey', 'answers', 'submitted_at']
        read_only_fields = ['user', 'submitted_at']

class AIInterventionSerializer(serializers.ModelSerializer):
    class Meta:
        model = AIIntervention
        fields = '__all__'
