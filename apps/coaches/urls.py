from django.urls import path
from . import views

app_name = 'coaches'

urlpatterns = [
    path('', views.coach_list, name='list'),
    path('create/', views.coach_create, name='create'),
    path('edit/<int:pk>/', views.coach_edit, name='edit'),
    path('delete/<int:pk>/', views.coach_delete, name='delete'),
]