from django.db import models
from django.conf import settings

class Curriculum(models.Model):
    STATUS_CHOICES = (
        ('ACTIVE', 'Active'),
        ('COMPLETED', 'Completed'),
        ('DROPPED', 'Dropped'),
    )
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='curriculums')
    course = models.ForeignKey('lectures.Course', on_delete=models.CASCADE, related_name='curriculums')
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='ACTIVE')
    start_date = models.DateTimeField(auto_now_add=True)
    target_date = models.DateTimeField()

    def __str__(self):
        return f"{self.user.username}'s Curriculum for {self.course.title}"

class CurriculumItem(models.Model):
    curriculum = models.ForeignKey(Curriculum, on_delete=models.CASCADE, related_name='items')
    lecture = models.ForeignKey('lectures.Lecture', on_delete=models.CASCADE)
    order_index = models.IntegerField()
    is_completed = models.BooleanField(default=False)
    completed_at = models.DateTimeField(null=True, blank=True)
    user_memo = models.TextField(blank=True, default='')

    class Meta:
        ordering = ['order_index']

class ReroutingLog(models.Model):
    curriculum = models.ForeignKey(Curriculum, on_delete=models.CASCADE, related_name='rerouting_logs')
    reason = models.CharField(max_length=200)
    old_path = models.JSONField()
    new_path = models.JSONField()
    created_at = models.DateTimeField(auto_now_add=True)
