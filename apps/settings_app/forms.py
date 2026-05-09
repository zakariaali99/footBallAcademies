from django import forms
from .models import AcademySettings

class AcademySettingsForm(forms.ModelForm):
    class Meta:
        model = AcademySettings
        fields = ['name', 'logo', 'phone', 'email', 'address', 'monthly_fee', 'currency_symbol']
        widgets = {
            'name': forms.TextInput(attrs={'class': 'form-control'}),
            'phone': forms.TextInput(attrs={'class': 'form-control'}),
            'email': forms.EmailInput(attrs={'class': 'form-control'}),
            'address': forms.TextInput(attrs={'class': 'form-control'}),
            'monthly_fee': forms.NumberInput(attrs={'class': 'form-control'}),
            'currency_symbol': forms.TextInput(attrs={'class': 'form-control'}),
        }
