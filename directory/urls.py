from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='index'),
    path('add_category/', views.add_category, name='add_category'),
    path('add_page/', views.add_page, name='add_page'),
    path('like/<int:category_id>/', views.like_category, name='like_category'),
    path('page/<int:page_id>/', views.page_click, name='page_click'),
]

