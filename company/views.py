from django.shortcuts import render
from .models import Works, Lives
from .forms import WorksForm, CompanySearchForm


def home(request):
    return render(request, 'company/home.html')


def insert_works(request):
    if request.method == 'POST':
        form = WorksForm(request.POST)
        if form.is_valid():
            form.save()
    else:
        form = WorksForm()
    return render(request, 'company/insert.html', {'form': form})

def employees_by_company(request):
    results = []
    if request.method == 'POST':
        form = CompanySearchForm(request.POST)
        if form.is_valid():
            company = form.cleaned_data['company_name']
            employees = Works.objects.filter(company_name=company)
            for emp in employees:
                try:
                    address = Lives.objects.get(person_name=emp.person_name)
                    results.append((emp.person_name, address.city))
                except Lives.DoesNotExist:
                    results.append((emp.person_name, "Unknown"))
    else:
        form = CompanySearchForm()
    return render(request, 'company/results.html', {'form': form, 'results': results})

