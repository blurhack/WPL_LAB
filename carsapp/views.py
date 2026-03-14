from django.shortcuts import render, redirect
from .forms import CarForm

def car_form_view(request):
    if request.method == 'POST':
        form = CarForm(request.POST)
        if form.is_valid():
            manufacturer = form.cleaned_data['manufacturer']
            model_name = form.cleaned_data['model_name']
            # Save to session
            request.session['manufacturer'] = manufacturer
            request.session['model_name'] = model_name
            return redirect('car_result')
    else:
        form = CarForm()
    return render(request, 'carsapp/car_form.html', {'form': form})

def car_result_view(request):
    manufacturer = request.session.get('manufacturer', 'Not selected')
    model_name = request.session.get('model_name', 'Not entered')
    return render(request, 'carsapp/result.html', {
        'manufacturer': manufacturer,
        'model_name': model_name
    })
