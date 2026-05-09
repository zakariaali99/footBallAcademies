from django.urls import path
from . import views

app_name = 'players'

urlpatterns = [
    path('', views.player_list, name='list'),
    path('add/', views.player_create, name='create'),
    path('<int:pk>/', views.player_profile, name='profile'),
    path('<int:pk>/edit/', views.player_edit, name='edit'),
]
