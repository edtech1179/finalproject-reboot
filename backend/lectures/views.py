from django.shortcuts import get_object_or_404
from rest_framework import generics, permissions, status
from rest_framework.response import Response
from rest_framework.views import APIView
from .models import Lecture, LectureChecklist

class LectureChecklistView(APIView):
    permission_classes = [permissions.IsAuthenticated]

    def get(self, request, lecture_id):
        checklist, created = LectureChecklist.objects.get_or_create(
            user=request.user, 
            lecture_id=lecture_id
        )
        return Response(checklist.checklist_data)

    def post(self, request, lecture_id):
        checklist, created = LectureChecklist.objects.get_or_create(
            user=request.user,
            lecture_id=lecture_id
        )
        checklist.checklist_data = request.data.get('checklist_data', {})
        checklist.save()
        return Response(checklist.checklist_data)

class InstructorConceptView(APIView):
    # Aggregated Checklist Data for Instructor
    permission_classes = [permissions.IsAuthenticated] # Should be IsInstructor

    def get(self, request):
        lectures = Lecture.objects.all()
        data = []
        for lecture in lectures:
            checklists = LectureChecklist.objects.filter(lecture=lecture)
            if not checklists.exists():
                continue
            
            concept_stats = {}
            total_students = checklists.count()
            
            # Aggregate failed concepts
            for cl in checklists:
                for concept, understood in cl.checklist_data.items():
                    if not understood:
                        concept_stats[concept] = concept_stats.get(concept, 0) + 1
            
            # Format: "Variable Scope": 40% (failed)
            weak_concepts = []
            for concept, count in concept_stats.items():
                fail_rate = (count / total_students) * 100
                if fail_rate >= 30: # Threshold: 30% failure
                    weak_concepts.append({
                        'name': concept,
                        'fail_rate': round(fail_rate, 1),
                        'failed_count': count
                    })
            
            if weak_concepts:
                data.append({
                    'lecture': lecture.title,
                    'weak_concepts': weak_concepts
                })
        
        return Response(data)
