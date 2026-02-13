from rest_framework import serializers
from .models import SkillBlock, UserSkill, Resume, StartupItem

class SkillBlockSerializer(serializers.ModelSerializer):
    related_lecture_id = serializers.IntegerField(source='related_lecture.id', read_only=True)
    related_lecture_title = serializers.CharField(source='related_lecture.title', read_only=True)

    class Meta:
        model = SkillBlock
        fields = ['id', 'name', 'category', 'criteria', 'related_lecture', 'related_lecture_id', 'related_lecture_title']

class UserSkillSerializer(serializers.ModelSerializer):
    skill_name = serializers.CharField(source='skill_block.name', read_only=True)
    
    class Meta:
        model = UserSkill
        fields = ['id', 'skill_block', 'skill_name', 'acquired_at', 'verification_source']

class ResumeSerializer(serializers.ModelSerializer):
    class Meta:
        model = Resume
        fields = ['id', 'title', 'content', 'created_at']

class StartupItemSerializer(serializers.ModelSerializer):
    class Meta:
        model = StartupItem
        fields = ['id', 'title', 'business_model_canvas', 'tech_stack_plan', 'created_at']
