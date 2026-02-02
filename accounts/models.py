from django.db import models
from django.contrib.auth.models import User

# class Person(models.Model):
#     tz = models.CharField(max_length = 10, primary_key = True)
#     f_name = models.CharField(max_length = 50)
#     l_name = models.CharField(max_length = 50)

#     def __str__(self):
#         return f"{self.f_name} {self.l_name}"

class Team(models.Model):
    name = models.CharField(max_length=100, unique=True)
    def __str__(self):
        return self.name
    
class CustomUser(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    ROLE_CHOICES = [
        ('Manager', 'מנהל'),
        ('Employee', 'עובד'),
    ]
    role = models.CharField(max_length=10, choices=ROLE_CHOICES, default='Employee')
    team = models.ForeignKey(Team, on_delete=models.SET_NULL, null=True, blank=True)
    def __str__(self):
        return f"{self.user.username} - {self.role}"

class Task(models.Model):
    STATUS_CHOICES = [
        ('new', 'חדש'),
        ('in_progress', 'בתהליך'),
        ('completed', 'הושלם'),
    ]
    title = models.CharField(max_length=200)
    description = models.TextField()
    due_date = models.DateField()
    assigned_to = models.ForeignKey(User, null=True, blank=True, on_delete=models.SET_NULL, related_name='accounts_tasks')

    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='new')
    team = models.ForeignKey(Team, on_delete=models.CASCADE)
    def __str__(self):
        return self.title

