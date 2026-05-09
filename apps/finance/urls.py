from django.urls import path
from . import views

app_name = 'finance'

urlpatterns = [
    path('', views.finance_overview, name='overview'),
    path('payment/add/', views.add_payment, name='add_payment'),
    path('expense/add/', views.add_expense, name='add_expense'),
]
