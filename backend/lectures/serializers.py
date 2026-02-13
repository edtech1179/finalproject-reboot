from rest_framework import serializers
from .models import Lecture, LectureNote

class LectureNoteSerializer(serializers.ModelSerializer):
    class Meta:
        model = LectureNote
        fields = ['id', 'summary_content', 'key_concepts', 'created_at']

class LectureSerializer(serializers.ModelSerializer):
    notes = LectureNoteSerializer(many=True, read_only=True)

    class Meta:
        model = Lecture
        fields = ['id', 'title', 'video_url', 'order_index', 'content_summary', 'notes']
