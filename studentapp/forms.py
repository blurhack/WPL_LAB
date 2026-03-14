from django import forms

SUBJECT_CHOICES = [
    ('Math', 'Mathematics'),
    ('Science', 'Science'),
    ('English', 'English'),
    ('History', 'History'),
    ('Computer', 'Computer Science'),
]

class StudentForm(forms.Form):
    name = forms.CharField(max_length=100, widget=forms.TextInput(attrs={
        'class': 'form-control',
        'placeholder': 'Enter your name'
    }))
    roll = forms.CharField(max_length=20, widget=forms.TextInput(attrs={
        'class': 'form-control',
        'placeholder': 'Enter roll number'
    }))
    subject = forms.ChoiceField(choices=SUBJECT_CHOICES, widget=forms.Select(attrs={
        'class': 'form-select'
    }))
