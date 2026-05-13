from django import forms
from django.core.exceptions import ValidationError
from .models import Payment, Expense
from common.forms import BaseForm


class PaymentForm(BaseForm):
    class Meta:
        model = Payment
        fields = ['player', 'amount', 'date', 'description', 'payment_method']
        widgets = {
            'player': forms.Select(attrs={'class': 'form-input'}),
            'amount': forms.NumberInput(attrs={'class': 'form-input', 'placeholder': '0.00', 'min': '0'}),
            'date': forms.DateInput(attrs={'class': 'form-input', 'type': 'date'}),
            'description': forms.TextInput(attrs={'class': 'form-input', 'placeholder': 'تفاصيل الدفعة'}),
            'payment_method': forms.Select(attrs={'class': 'form-input'}),
        }

    def clean_amount(self):
        amount = self.cleaned_data.get('amount')
        if amount is not None and amount <= 0:
            raise ValidationError('المبلغ يجب أن يكون أكبر من صفر')
        return amount


class ExpenseForm(BaseForm):
    class Meta:
        model = Expense
        fields = ['title', 'amount', 'date', 'category', 'notes']
        widgets = {
            'title': forms.TextInput(attrs={'class': 'form-input', 'placeholder': 'وصف المصروف'}),
            'amount': forms.NumberInput(attrs={'class': 'form-input', 'placeholder': '0.00', 'min': '0'}),
            'date': forms.DateInput(attrs={'class': 'form-input', 'type': 'date'}),
            'category': forms.Select(attrs={'class': 'form-input'}),
            'notes': forms.Textarea(attrs={'class': 'form-input', 'rows': 3}),
        }

    def clean_amount(self):
        amount = self.cleaned_data.get('amount')
        if amount is not None and amount <= 0:
            raise ValidationError('المبلغ يجب أن يكون أكبر من صفر')
        return amount
