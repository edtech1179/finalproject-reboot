from rest_framework import serializers
from .models import AIChatSession, AIChatMessage

class AIChatMessageSerializer(serializers.ModelSerializer):
    class Meta:
        model = AIChatMessage
        fields = ['id', 'sender', 'message', 'created_at']

class AIChatSessionSerializer(serializers.ModelSerializer):
    messages = AIChatMessageSerializer(many=True, read_only=True)
    
    class Meta:
        model = AIChatSession
        fields = ['id', 'lecture', 'start_time', 'messages']
