from django import forms
from .models import Works

class WorksForm(forms.ModelForm):
    class Meta:
        model = Works
        fields = ['person_name', 'company_name', 'salary']

class CompanySearchForm(forms.Form):
    company_name = forms.CharField(max_length=100)


class EmployeeForm(forms.Form):
    person_name = forms.CharField(max_length=100)
    company_name = forms.CharField(max_length=100)
    salary = forms.IntegerField()
    street = forms.CharField(max_length=200)
    city = forms.CharField(max_length=100)