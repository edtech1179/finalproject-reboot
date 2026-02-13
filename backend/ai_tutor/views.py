from rest_framework import generics, status, permissions
from rest_framework.response import Response
from rest_framework.views import APIView
from django.shortcuts import get_object_or_404
from .models import AIChatSession, AIChatMessage
from .serializers import AIChatSessionSerializer, AIChatMessageSerializer
from .utils import generate_rag_response, search_similar_lectures
from lectures.models import Lecture

class ChatSessionListView(generics.ListCreateAPIView):
    serializer_class = AIChatSessionSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        return AIChatSession.objects.filter(user=self.request.user)

    def perform_create(self, serializer):
        serializer.save(user=self.request.user)

class ChatMessageView(APIView):
    permission_classes = [permissions.IsAuthenticated]

    def post(self, request, session_id):
        session = get_object_or_404(AIChatSession, id=session_id, user=request.user)
        user_message = request.data.get('message')
        
        if not user_message:
            return Response({"error": "Message is required"}, status=status.HTTP_400_BAD_REQUEST)

        # 1. Save User Message
        AIChatMessage.objects.create(session=session, sender='USER', message=user_message)

        # 2. RAG Logic
        # Get context lectures (currently linked lecture + similar ones)
        context_lectures = []
        if session.lecture:
            context_lectures.append(session.lecture)
        
        # Search for similar content
        similar_lectures = search_similar_lectures(user_message, limit=2)
        for l in similar_lectures:
            if l not in context_lectures:
                context_lectures.append(l)

        # Get Chat History
        chat_history = session.messages.order_by('created_at')[:10] # Last 10 messages

        # Generate AI Response
        ai_response_text = generate_rag_response(user_message, context_lectures, chat_history)

        # 3. Save AI Message
        ai_message = AIChatMessage.objects.create(session=session, sender='AI', message=ai_response_text)

        return Response(AIChatMessageSerializer(ai_message).data, status=status.HTTP_201_CREATED)
