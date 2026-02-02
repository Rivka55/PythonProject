


from django.db import models
from django.contrib.auth.models import User

STATUS_CHOICES = [
    ('new', 'חדש'),
    ('in_progress', 'בתהליך'),
    ('completed', 'הושלם'),
]

# task/models.py
class Task(models.Model):
    title = models.CharField(max_length=200)
    description = models.TextField()
    due_date = models.DateField()
    status = models.CharField(max_length=20, default="חדש")
    assigned_to = models.ForeignKey(User, null=True, blank=True, on_delete=models.SET_NULL)
    team = models.CharField(max_length=50, null=True, blank=True)  # <-- שדה צוות

    def __str__(self):
        return self.title
