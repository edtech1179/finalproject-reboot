import json
from rest_framework import generics, status, permissions
from rest_framework.response import Response
from rest_framework.views import APIView
from django.shortcuts import get_object_or_404
from django.utils import timezone
from .models import InterviewPersona, InterviewSession, InterviewMessage, InterviewFeedback
from .serializers import InterviewPersonaSerializer, InterviewSessionSerializer, InterviewMessageSerializer
from .utils import generate_interview_response, generate_interview_feedback

class PersonaListView(generics.ListAPIView):
    queryset = InterviewPersona.objects.all()
    serializer_class = InterviewPersonaSerializer
    permission_classes = [permissions.IsAuthenticated]

class InterviewSessionListCreateView(generics.ListCreateAPIView):
    serializer_class = InterviewSessionSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        return InterviewSession.objects.filter(user=self.request.user)

    def perform_create(self, serializer):
        serializer.save(user=self.request.user)

class InterviewChatView(APIView):
    permission_classes = [permissions.IsAuthenticated]

    def post(self, request, session_id):
        session = get_object_or_404(InterviewSession, id=session_id, user=request.user)
        user_content = request.data.get('content')
        
        if not user_content:
            return Response({"error": "Content is required"}, status=status.HTTP_400_BAD_REQUEST)

        # 1. Save User Message
        InterviewMessage.objects.create(session=session, sender='USER', content=user_content)

        # 2. Generate AI Response
        ai_response_text = generate_interview_response(session, user_content)
        
        # 3. Save AI Message
        ai_message = InterviewMessage.objects.create(session=session, sender='AI', content=ai_response_text)

        return Response(InterviewMessageSerializer(ai_message).data, status=status.HTTP_201_CREATED)

class InterviewEndView(APIView):
    permission_classes = [permissions.IsAuthenticated]

    def post(self, request, session_id):
        session = get_object_or_404(InterviewSession, id=session_id, user=request.user)
        session.end_time = timezone.now()
        session.save()
        
        # Generate Feedback
        feedback_str = generate_interview_feedback(session)
        
        try:
            start = feedback_str.find('{')
            end = feedback_str.rfind('}') + 1
            json_str = feedback_str[start:end]
            feedback_data = json.loads(json_str)
        except:
            feedback_data = {
                "strengths": "Analysis failed",
                "weaknesses": "Analysis failed",
                "improvement_plan": feedback_str
            }
            
        InterviewFeedback.objects.create(
            session=session,
            strengths=feedback_data.get('strengths', ''),
            weaknesses=feedback_data.get('weaknesses', ''),
            improvement_plan=feedback_data.get('improvement_plan', '') + "\n\n[Expert Advice]\n" + feedback_data.get('expert_advice', ''),
            detailed_scores={
                'technical': feedback_data.get('technical_score', 0),
                'communication': feedback_data.get('communication_score', 0),
                'problem_solving': feedback_data.get('problem_solving_score', 0)
            }
        )
        
        return Response({"message": "Interview ended", "feedback": feedback_data}, status=status.HTTP_200_OK)
