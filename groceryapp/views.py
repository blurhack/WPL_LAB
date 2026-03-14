from django.shortcuts import render
from .forms import GroceryForm

ITEM_PRICES = {
    'Wheat': 40,
    'Jaggery': 60,
    'Dal': 80,
    'Rice' : 39,
}

def grocery_view(request):
    selected_items = []
    total_price = 0
    if request.method == 'POST':
        form = GroceryForm(request.POST)
        if form.is_valid():
            selected_items = form.cleaned_data['items']
    else:
        form = GroceryForm()

    # Build table data and calculate total
    table_data = []
    for item in selected_items:
        price = ITEM_PRICES[item]
        table_data.append((item, price))
        total_price += price

    return render(request, 'groceryapp/grocery.html', {
        'form': form,
        'table_data': table_data,
        'total_price': total_price,
        'item_count': len(table_data)
    })
