from django.urls import path
from . import views

app_name = 'attendance'

urlpatterns = [
    path('', views.daily_attendance, name='daily'),
    path('history/', views.attendance_history, name='history'),
]
