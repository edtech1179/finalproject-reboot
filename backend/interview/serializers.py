from rest_framework import serializers
from .models import InterviewPersona, InterviewSession, InterviewMessage, InterviewFeedback

class InterviewPersonaSerializer(serializers.ModelSerializer):
    class Meta:
        model = InterviewPersona
        fields = '__all__'

class InterviewMessageSerializer(serializers.ModelSerializer):
    class Meta:
        model = InterviewMessage
        fields = ['id', 'sender', 'content', 'created_at']

class InterviewFeedbackSerializer(serializers.ModelSerializer):
    class Meta:
        model = InterviewFeedback
        fields = ['strengths', 'weaknesses', 'improvement_plan']

class InterviewSessionSerializer(serializers.ModelSerializer):
    persona_name = serializers.CharField(source='persona.name', read_only=True)
    messages = InterviewMessageSerializer(many=True, read_only=True)
    feedback = InterviewFeedbackSerializer(read_only=True)
    
    class Meta:
        model = InterviewSession
        fields = ['id', 'persona', 'persona_name', 'start_time', 'end_time', 'score', 'messages', 'feedback']
