from django import forms
from django.core.exceptions import ValidationError
from .models import Product, Sale
from common.forms import BaseForm


class ProductForm(BaseForm):
    class Meta:
        model = Product
        fields = ['name', 'price', 'quantity', 'description', 'icon', 'is_active']
        widgets = {
            'name': forms.TextInput(attrs={'class': 'form-input', 'placeholder': 'اسم المنتج'}),
            'price': forms.NumberInput(attrs={'class': 'form-input', 'placeholder': '0.00', 'min': '0'}),
            'quantity': forms.NumberInput(attrs={'class': 'form-input', 'placeholder': '0', 'min': '0'}),
            'description': forms.Textarea(attrs={'class': 'form-input', 'rows': 2}),
            'icon': forms.TextInput(attrs={'class': 'form-input', 'placeholder': 'inventory_2'}),
            'is_active': forms.CheckboxInput(attrs={'class': 'form-check-input'}),
        }

    def clean_price(self):
        price = self.cleaned_data.get('price')
        if price is not None and price <= 0:
            raise ValidationError('السعر يجب أن يكون أكبر من صفر')
        return price

    def clean_quantity(self):
        quantity = self.cleaned_data.get('quantity')
        if quantity is not None and quantity < 0:
            raise ValidationError('الكمية لا يمكن أن تكون سالبة')
        return quantity


class SaleForm(BaseForm):
    class Meta:
        model = Sale
        fields = ['player', 'product', 'quantity']
        widgets = {
            'player': forms.Select(attrs={'class': 'form-input'}),
            'product': forms.Select(attrs={'class': 'form-input'}),
            'quantity': forms.NumberInput(attrs={'class': 'form-input', 'min': '1'}),
        }

    def clean_quantity(self):
        quantity = self.cleaned_data.get('quantity')
        if quantity is not None and quantity < 1:
            raise ValidationError('الكمية يجب أن تكون 1 على الأقل')
        return quantity
