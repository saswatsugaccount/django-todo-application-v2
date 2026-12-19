from django import forms
from .models import Todo


class TodoForm(forms.ModelForm):

    title = forms.CharField(
        required=False,
        max_length=150,
        widget=forms.TextInput(attrs={
            'placeholder': 'Enter task title',
            'class': 'form-control'
        })
    )

    class Meta:
        model = Todo
        fields = ['title', 'description', 'completed']

        widgets = {
            'description': forms.Textarea(attrs={
                'placeholder': 'Enter task description',
                'rows': 4,
                'class': 'form-control'
            }),
        }

    def clean_title(self):
        title = self.cleaned_data.get('title', '')

        if not title.strip():
            raise forms.ValidationError(
                'Task title cannot be empty or contain only whitespace.'
            )

        return title.strip()
