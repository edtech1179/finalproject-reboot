from rest_framework import serializers
from .models import Curriculum, CurriculumItem, ReroutingLog
from lectures.models import Course, Lecture
from lectures.serializers import LectureSerializer

class CurriculumItemSerializer(serializers.ModelSerializer):
    lecture_details = LectureSerializer(source='lecture', read_only=True)
    
    class Meta:
        model = CurriculumItem
        fields = ['id', 'lecture', 'lecture_details', 'order_index', 'is_completed', 'completed_at', 'user_memo']

class CurriculumSerializer(serializers.ModelSerializer):
    items = CurriculumItemSerializer(many=True, read_only=True)
    course_title = serializers.CharField(source='course.title', read_only=True)
    
    class Meta:
        model = Curriculum
        fields = ['id', 'user', 'course', 'course_title', 'status', 'start_date', 'target_date', 'items']

class ReroutingLogSerializer(serializers.ModelSerializer):
    class Meta:
        model = ReroutingLog
        fields = '__all__'
