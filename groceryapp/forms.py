from django import forms

class GroceryForm(forms.Form):
    WHEAT = 'Wheat'
    JAGGERY = 'Jaggery'
    DAL = 'Dal'

    GROCERY_CHOICES = [
        (WHEAT, 'Wheat'),
        (JAGGERY, 'Jaggery'),
        (DAL, 'Dal'),
    ]

    items = forms.MultipleChoiceField(
        choices=GROCERY_CHOICES,
        widget=forms.CheckboxSelectMultiple
    )
