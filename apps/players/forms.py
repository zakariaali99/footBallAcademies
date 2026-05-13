from django import forms
from django.core.exceptions import ValidationError
from .models import Player
from common.forms import BaseForm
import re


class PlayerForm(BaseForm):
    class Meta:
        model = Player
        fields = ['full_name', 'birth_date', 'phone', 'parent_phone', 'address', 'group', 'photo', 'status', 'notes']
        widgets = {
            'full_name': forms.TextInput(attrs={'class': 'form-input', 'placeholder': 'الاسم بالكامل'}),
            'birth_date': forms.DateInput(attrs={'class': 'form-input', 'type': 'date'}),
            'phone': forms.TextInput(attrs={'class': 'form-input', 'placeholder': 'رقم هاتف اللاعب'}),
            'parent_phone': forms.TextInput(attrs={'class': 'form-input', 'placeholder': 'رقم هاتف ولي الأمر'}),
            'address': forms.Textarea(attrs={'class': 'form-input', 'rows': 3}),
            'group': forms.Select(attrs={'class': 'form-input'}),
            'status': forms.Select(attrs={'class': 'form-input'}),
            'notes': forms.Textarea(attrs={'class': 'form-input', 'rows': 3}),
        }

    def clean_full_name(self):
        full_name = self.cleaned_data.get('full_name', '').strip()
        if full_name and len(full_name) < 3:
            raise ValidationError('الاسم يجب أن يكون 3 أحرف على الأقل')
        return full_name

    def clean_parent_phone(self):
        parent_phone = self.cleaned_data.get('parent_phone', '').strip()
        if parent_phone:
            parent_phone = re.sub(r'[\s\-\(\)]', '', parent_phone)
            if not re.match(r'^\+?[0-9]{8,15}$', parent_phone):
                raise ValidationError('رقم هاتف ولي الأمر غير صالح')
        return parent_phone

    def clean_phone(self):
        phone = self.cleaned_data.get('phone', '').strip()
        if phone:
            phone = re.sub(r'[\s\-\(\)]', '', phone)
            if not re.match(r'^\+?[0-9]{8,15}$', phone):
                raise ValidationError('رقم الهاتف غير صالح')
        return phone

    def clean_birth_date(self):
        from datetime import date
        birth_date = self.cleaned_data.get('birth_date')
        if birth_date:
            age = (date.today() - birth_date).days // 365
            if age < 5 or age > 50:
                raise ValidationError('العمر يجب أن يكون بين 5 و 50 سنة')
        return birth_date
