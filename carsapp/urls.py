from django.urls import path
from . import views

urlpatterns = [
    path('car/', views.car_form_view, name='car_form'),
    path('car/result/', views.car_result_view, name='car_result'),
]
