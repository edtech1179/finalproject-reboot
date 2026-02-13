from django.contrib import admin
from .models import ResearchLog, Survey, SurveyResponse, AIIntervention

@admin.register(ResearchLog)
class ResearchLogAdmin(admin.ModelAdmin):
    list_display = ('user', 'event_type', 'timestamp')
    list_filter = ('event_type', 'timestamp')
    search_fields = ('user__username', 'event_type')

@admin.register(Survey)
class SurveyAdmin(admin.ModelAdmin):
    list_display = ('title', 'trigger_point', 'is_active', 'created_at')
    list_filter = ('is_active', 'trigger_point')

@admin.register(SurveyResponse)
class SurveyResponseAdmin(admin.ModelAdmin):
    list_display = ('user', 'survey', 'submitted_at')
    list_filter = ('survey', 'submitted_at')

@admin.register(AIIntervention)
class AIInterventionAdmin(admin.ModelAdmin):
    list_display = ('user', 'student_action_after', 'timestamp')
    list_filter = ('student_action_after', 'timestamp')
