from django.urls import path
from . import views

urlpatterns = [
    path('', views.captcha_page, name='captcha_page'),
]
