from django.db import models
from django.conf import settings
from pgvector.django import VectorField

class Course(models.Model):
    title = models.CharField(max_length=200)
    description = models.TextField()
    created_by = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='courses')
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title

class Lecture(models.Model):
    course = models.ForeignKey(Course, on_delete=models.CASCADE, related_name='lectures')
    title = models.CharField(max_length=200)
    video_url = models.URLField()
    order_index = models.IntegerField()
    content_summary = models.TextField(blank=True, help_text="AI-generated summary of the lecture content (IP safe).")
    embedding = VectorField(dimensions=768, blank=True, null=True)

    def __str__(self):
        return self.title

class LectureNote(models.Model):
    lecture = models.ForeignKey(Lecture, on_delete=models.CASCADE, related_name='notes')
    summary_content = models.TextField()
    key_concepts = models.JSONField(default=list)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Note for {self.lecture.title}"

class Quiz(models.Model):
    lecture = models.ForeignKey(Lecture, on_delete=models.CASCADE, related_name='quizzes')
    questions = models.JSONField(default=list)  # List of questions
    
    def __str__(self):
        return f"Quiz for {self.lecture.title}"

class QuizAttempt(models.Model):
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='quiz_attempts')
    quiz = models.ForeignKey(Quiz, on_delete=models.CASCADE, related_name='attempts')
    score = models.IntegerField()
    passed = models.BooleanField(default=False)
    attempted_at = models.DateTimeField(auto_now_add=True)

class LectureChecklist(models.Model):
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='checklists')
    lecture = models.ForeignKey(Lecture, on_delete=models.CASCADE, related_name='checklists')
    checklist_data = models.JSONField(default=dict)  # {"Concept A": true, "Concept B": false}
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        unique_together = ('user', 'lecture')

    def __str__(self):
        return f"Checklist for {self.user.username} - {self.lecture.title}"
