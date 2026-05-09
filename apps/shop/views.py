from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from academy_project.decorators import accountant_required
from .models import Product, Sale
from .forms import ProductForm, SaleForm
from apps.players.models import Player
from django.contrib import messages
from django.db.models import Sum
from datetime import date
from apps.settings_app.models import AcademySettings

@login_required
def product_list(request):
    """قائمة المنتجات"""
    products = Product.objects.all()
    return render(request, 'shop/products.html', {'products': products})

@login_required
@accountant_required
def record_sale(request):
    """تسجيل عملية بيع"""
    if request.method == 'POST':
        form = SaleForm(request.POST)
        if form.is_valid():
            sale = form.save(commit=False)
            product = sale.product
            
            if product.quantity < sale.quantity:
                messages.error(request, f'الكمية المتاحة من {product.name} غير كافية (الموجود {product.quantity})')
                return render(request, 'shop/record_sale.html', {'form': form})
            
            sale.total_price = product.price * sale.quantity
            sale.sold_by = request.user
            sale.save()
            
            # تحديث المخزون
            product.quantity -= sale.quantity
            product.save()
            
            academy = AcademySettings.get_settings()
            messages.success(request, f'تم تسجيل عملية البيع بنجاح بقمية {sale.total_price} {academy.currency_symbol}')
            return redirect('shop:products')
    else:
        form = SaleForm()
        
    return render(request, 'shop/record_sale.html', {'form': form})

@login_required
@accountant_required
def add_product(request):
    """إضافة منتج جديد"""
    if request.method == 'POST':
        form = ProductForm(request.POST, request.FILES)
        if form.is_valid():
            product = form.save()
            messages.success(request, f'تم إضافة المنتج {product.name}')
            return redirect('shop:products')
    else:
        form = ProductForm()
        
    return render(request, 'shop/add_product.html', {'form': form})
