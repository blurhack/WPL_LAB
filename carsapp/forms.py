from django import forms

CAR_CHOICES = [
    ('BMW', 'BMW'),
    ('Honda', 'Honda'),
    ('Ford', 'Ford'),
    ('BMW', 'BMW'),
    ('Tesla', 'Tesla'),
    ('SW', 'SW'),
]

class CarForm(forms.Form):
    manufacturer = forms.ChoiceField(
        choices=CAR_CHOICES,
        widget=forms.Select(attrs={'class': 'form-select form-select-lg'})
    )
    model_name = forms.CharField(
        max_length=100,
        widget=forms.TextInput(attrs={
            'class': 'form-control form-control-lg',
            'placeholder': 'Enter model name'
        })
    )
