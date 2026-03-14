from django.urls import path
from . import views
from django.urls import path, include

urlpatterns = [
    path("", views.cover_generator, name="cover_generator"),
]
