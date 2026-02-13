import json
from rest_framework import generics, status, permissions
from rest_framework.response import Response
from rest_framework.views import APIView
from .models import SkillBlock, UserSkill, Resume, StartupItem
from .serializers import SkillBlockSerializer, UserSkillSerializer, ResumeSerializer, StartupItemSerializer
from .utils import generate_resume_content, generate_startup_item

class UserSkillListView(generics.ListCreateAPIView):
    serializer_class = UserSkillSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        return UserSkill.objects.filter(user=self.request.user)

    def perform_create(self, serializer):
        serializer.save(user=self.request.user)

class ResumeListCreateView(generics.ListCreateAPIView):
    serializer_class = ResumeSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        return Resume.objects.filter(user=self.request.user)

    def perform_create(self, serializer):
        # AI Generation Logic
        user = self.request.user
        user_skills = UserSkill.objects.filter(user=user)
        
        generated_content = generate_resume_content(user.profile, user_skills)
        serializer.save(user=user, content=generated_content)

class StartupItemListCreateView(generics.ListCreateAPIView):
    serializer_class = StartupItemSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        return StartupItem.objects.filter(user=self.request.user)

    def create(self, request, *args, **kwargs):
        user = self.request.user
        title = request.data.get('title')
        
        if not title:
            return Response({"error": "Title is required"}, status=status.HTTP_400_BAD_REQUEST)

        user_skills = UserSkill.objects.filter(user=user)
        ai_response_str = generate_startup_item(user.profile, user_skills, title)
        
        # Robust JSON parsing
        try:
            # Try to find JSON block in markdown
            start = ai_response_str.find('{')
            end = ai_response_str.rfind('}') + 1
            if start != -1 and end != -1:
                json_str = ai_response_str[start:end]
                ai_data = json.loads(json_str)
                bmc = ai_data.get('business_model_canvas', {})
                tech_plan = ai_data.get('tech_stack_plan', "")
            else:
                raise ValueError("No JSON found")
            
        except Exception as e:
            print(f"JSON Parse Error: {e}")
            bmc = {}
            tech_plan = ai_response_str # Fallback to raw text

        startup_item = StartupItem.objects.create(
            user=user,
            title=title,
            business_model_canvas=bmc,
            tech_stack_plan=tech_plan
        )
        
        return Response(StartupItemSerializer(startup_item).data, status=status.HTTP_201_CREATED)
