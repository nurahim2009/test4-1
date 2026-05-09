from django import forms
from .models import Task

class TaskForm(forms.ModelForm):
    class Meta:
        model = Task
        fields = ['title', 'description']
        # Добавим немного красоты через CSS-классы
        widgets = {
            'title': forms.TextInput(attrs={'placeholder': 'Название задачи'}),
            'description': forms.Textarea(attrs={'placeholder': 'Описание...', 'rows': 3}),
        }