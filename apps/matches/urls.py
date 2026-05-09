from django.urls import path
from . import views

app_name = 'matches'

urlpatterns = [
    path('', views.match_list, name='list'),
    path('add/', views.match_create, name='create'),
    path('<int:pk>/', views.match_detail, name='detail'),
]
