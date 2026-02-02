
from django import forms
from .models import CustomUser, Task

class TaskForm(forms.ModelForm):
    class Meta:
        model = Task
        fields = ['title', 'description', 'due_date']

class UserForm(forms.ModelForm):
    class Meta:
        model = CustomUser
        fields = ['role','team']