from django import forms

from .models import Syllabus, Topic


class SyllabusForm(forms.ModelForm):
    class Meta:
        model = Syllabus
        fields = [
            'subject', 'code', 'faculty', 'department', 'teacher', 'phone',
            'credits', 'semester', 'goal', 'learning_outcomes', 'assessment',
            'literature',
        ]
        widgets = {
            'goal': forms.Textarea(attrs={'rows': 5}),
            'learning_outcomes': forms.Textarea(attrs={'rows': 4}),
            'assessment': forms.Textarea(attrs={'rows': 4}),
            'literature': forms.Textarea(attrs={'rows': 4}),
        }


class TopicForm(forms.ModelForm):
    class Meta:
        model = Topic
        fields = ['number', 'title', 'hours', 'description', 'questions']
        widgets = {
            'description': forms.Textarea(attrs={'rows': 4}),
            'questions': forms.Textarea(attrs={'rows': 4, 'placeholder': 'Ҳар саволро дар сатри нав нависед'}),
        }
