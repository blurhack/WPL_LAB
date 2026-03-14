from django.shortcuts import render
from .forms import StudentForm

students_list = []

def student_form(request):
    global students_list
    total_percentage = None

    if request.method == 'POST':
        form = StudentForm(request.POST)
        if form.is_valid():
            data = form.cleaned_data
            # Calculate total percentage for all 5 subjects
            total = data['english'] + data['physics'] + data['chemistry'] + data['math'] + data['computer']
            percentage = round(total / 5, 2)
            total_percentage = percentage

            # Add student to list
            students_list.append({
                'name': data['name'],
                'dob': data['dob'],
                'address': data['address'],
                'contact': data['contact'],
                'email': data['email'],
                'english': data['english'],
                'physics': data['physics'],
                'chemistry': data['chemistry'],
                'math': data['math'],
                'computer': data['computer'],
                'percentage': percentage
            })
    else:
        form = StudentForm()

    return render(request, 'teset/student_form.html', {
        'form': form,
        'students': students_list,
        'total_percentage': total_percentage
    })
