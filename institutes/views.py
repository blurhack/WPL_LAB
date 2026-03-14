from django.shortcuts import render
from .models import Institute

def show_institutes(request):
    institutes = Institute.objects.all()
    details = None

    if request.method == "POST":
        selected_id = request.POST.get("institute")
        if selected_id:
            selected = Institute.objects.get(institute_id=selected_id)
            details = {
                "name": selected.name,
                "courses": selected.no_of_courses
            }

    return render(request, 'institutes/list.html', {
        'institutes': institutes,
        'details': details
    })
