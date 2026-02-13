from django.db import models
from django.conf import settings

class InterviewPersona(models.Model):
    STYLE_CHOICES = (
        ('STRICT', 'Strict'),
        ('FRIENDLY', 'Friendly'),
        ('CHALLENGING', 'Challenging'),
    )
    name = models.CharField(max_length=100)
    role = models.CharField(max_length=100)
    prompt_template = models.TextField()
    style = models.CharField(max_length=20, choices=STYLE_CHOICES)

    def __str__(self):
        return self.name

class InterviewSession(models.Model):
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='interview_sessions')
    persona = models.ForeignKey(InterviewPersona, on_delete=models.CASCADE)
    resume = models.ForeignKey('portfolio.Resume', on_delete=models.SET_NULL, null=True, blank=True)
    start_time = models.DateTimeField(auto_now_add=True)
    end_time = models.DateTimeField(null=True, blank=True)
    score = models.IntegerField(null=True, blank=True)

class InterviewMessage(models.Model):
    SENDER_CHOICES = (
        ('USER', 'User'),
        ('AI', 'AI'),
    )
    session = models.ForeignKey(InterviewSession, on_delete=models.CASCADE, related_name='messages')
    sender = models.CharField(max_length=10, choices=SENDER_CHOICES)
    content = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

class InterviewFeedback(models.Model):
    session = models.OneToOneField(InterviewSession, on_delete=models.CASCADE, related_name='feedback')
    strengths = models.TextField()
    weaknesses = models.TextField()
    improvement_plan = models.TextField()
    detailed_scores = models.JSONField(default=dict, blank=True)
