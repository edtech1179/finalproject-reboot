from django.db import models
from django.conf import settings

class SkillBlock(models.Model):
    name = models.CharField(max_length=100)
    category = models.CharField(max_length=100)
    criteria = models.TextField()
    related_lecture = models.ForeignKey('lectures.Lecture', on_delete=models.SET_NULL, null=True, blank=True, related_name='skill_blocks')

    def __str__(self):
        return self.name

class UserSkill(models.Model):
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='skills')
    skill_block = models.ForeignKey(SkillBlock, on_delete=models.CASCADE)
    acquired_at = models.DateTimeField(auto_now_add=True)
    verification_source = models.CharField(max_length=200)

class Resume(models.Model):
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='resumes')
    title = models.CharField(max_length=200)
    content = models.TextField()  # Generated Markdown
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

class ResumeItem(models.Model):
    resume = models.ForeignKey(Resume, on_delete=models.CASCADE, related_name='items')
    skill_block = models.ForeignKey(SkillBlock, on_delete=models.CASCADE)
    description = models.TextField()

class StartupItem(models.Model):
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='startup_items')
    title = models.CharField(max_length=200)
    business_model_canvas = models.JSONField(default=dict)
    tech_stack_plan = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)
