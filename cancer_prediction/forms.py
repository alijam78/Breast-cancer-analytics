from django import forms
from .models import Project


class ProjectForm(forms.ModelForm):

    class Meta:
        model = Project

        fields = [
            'name',
            'description',
            'status',
        ]

        widgets = {
            'name': forms.TextInput(attrs={
                'placeholder': 'Enter project name'
            }),

            'description': forms.Textarea(attrs={
                'placeholder': 'Describe this project',
                'rows': 5
            }),

            'status': forms.Select(),
        }