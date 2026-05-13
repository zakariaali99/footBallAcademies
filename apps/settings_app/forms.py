from django import forms
from django.core.exceptions import ValidationError
from .models import AcademySettings
from common.forms import BaseForm


class AcademySettingsForm(BaseForm):
    class Meta:
        model = AcademySettings
        fields = ['name', 'logo', 'phone', 'email', 'address', 'monthly_fee', 'currency_symbol']
        widgets = {
            'name': forms.TextInput(attrs={'class': 'form-input'}),
            'logo': forms.ClearableFileInput(attrs={'class': 'form-input'}),
            'phone': forms.TextInput(attrs={'class': 'form-input'}),
            'email': forms.EmailInput(attrs={'class': 'form-input'}),
            'address': forms.TextInput(attrs={'class': 'form-input'}),
            'monthly_fee': forms.NumberInput(attrs={'class': 'form-input'}),
            'currency_symbol': forms.TextInput(attrs={'class': 'form-input'}),
        }

    def clean_email(self):
        email = self.cleaned_data.get('email', '').strip()
        if email and '@' not in email:
            raise ValidationError('البريد الإلكتروني غير صالح')
        return email

    def clean_monthly_fee(self):
        fee = self.cleaned_data.get('monthly_fee')
        if fee is not None and fee < 0:
            raise ValidationError('الاشتراك الشهري لا يمكن أن يكون سالباً')
        return fee
