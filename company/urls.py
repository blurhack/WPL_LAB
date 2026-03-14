from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='company_home'),
    path('insert/', views.insert_works, name='insert_works'),
    path('search/', views.employees_by_company, name='employees_by_company'),
]

