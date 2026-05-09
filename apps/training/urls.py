from django.urls import path
from . import views

app_name = 'training'

urlpatterns = [
    path('', views.schedule_list, name='schedule'),
    path('add/', views.add_training, name='add'),
]
