from django.urls import path
from . import views

app_name = 'users'

urlpatterns = [
    path('', views.user_list, name='list'),
    path('create/', views.user_create, name='create'),
    path('edit/<int:pk>/', views.user_edit, name='edit'),
    path('delete/<int:pk>/', views.user_delete, name='delete'),
]