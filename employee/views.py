from django.shortcuts import render
from datetime import date, datetime

# Sample employee data
EMPLOYEES = [
    {'id': '55', 'name': 'Sk'},
    {'id': '67', 'name': 'Harsha'},
    {'id': '43', 'name': 'VINAY'},
    {'id': '45', 'name': 'raj'},
]

def promotion_check(request):
    result = None

    if request.method == 'POST':
        emp_id = request.POST.get('employee')
        doj = request.POST.get('doj')  # format: YYYY-MM-DD
        if doj:
            doj_date = datetime.strptime(doj, '%Y-%m-%d').date()
            today = date.today()
            experience = (today - doj_date).days / 365.25  # years
            result = "YES" if experience > 5 else "NO"

    return render(request, 'employee/promotion.html', {
        'employees': EMPLOYEES,
        'result': result
    })
