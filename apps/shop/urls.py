from django.urls import path
from . import views

app_name = 'shop'

urlpatterns = [
    path('', views.product_list, name='products'),
    path('add/', views.add_product, name='add_product'),
    path('sell/', views.record_sale, name='record_sale'),
]
