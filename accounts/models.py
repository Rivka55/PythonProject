


from django.db import models
class Person(models.Model):
    tz = models.CharField(max_length = 10, primary_key = True)
    f_name = models.CharField(max_length = 50)
    l_name = models.CharField(max_length = 50)

    def __str__(self):
        return f"{self.f_name} {self.l_name}"
from django.db import models
from django.contrib.auth.models import User

STATUS_CHOICES = [
    ('new', 'חדש'),
    ('in_progress', 'בתהליך'),
    ('completed', 'הושלם'),
]

class Task(models.Model):
    title = models.CharField(max_length=200)
    description = models.TextField()
    due_date = models.DateField()
    assigned_to = models.ForeignKey(User, null=True, blank=True, on_delete=models.SET_NULL, related_name='accounts_tasks')

    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='new')
    team = models.CharField(max_length=50, blank=True)
    def __str__(self):
        return self.title

