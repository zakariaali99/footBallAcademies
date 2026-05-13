from django import forms
from django.core.exceptions import ValidationError
from .models import Group
from django.contrib.auth import get_user_model
from common.forms import BaseForm

User = get_user_model()


class GroupForm(BaseForm):
    class Meta:
        model = Group
        fields = ['name', 'age_from', 'age_to', 'coach', 'description', 'is_active']
        widgets = {
            'name': forms.TextInput(attrs={'class': 'form-input', 'placeholder': 'اسم المجموعة'}),
            'age_from': forms.NumberInput(attrs={'class': 'form-input', 'placeholder': 'من', 'min': '1'}),
            'age_to': forms.NumberInput(attrs={'class': 'form-input', 'placeholder': 'إلى', 'min': '1'}),
            'coach': forms.Select(attrs={'class': 'form-input'}),
            'description': forms.Textarea(attrs={'class': 'form-input', 'rows': 3}),
            'is_active': forms.CheckboxInput(attrs={'class': 'form-check-input'}),
        }

    def clean(self):
        cleaned_data = super().clean()
        age_from = cleaned_data.get('age_from')
        age_to = cleaned_data.get('age_to')

        if age_from is not None and age_to is not None:
            if age_from > age_to:
                raise ValidationError('العمر الأدنى يجب أن يكون أقل من أو يساوي العمر الأعلى')
            if age_from < 1 or age_to < 1:
                raise ValidationError('العمر يجب أن يكون رقم موجب')
        return cleaned_data

    def clean_name(self):
        name = self.cleaned_data.get('name', '').strip()
        if name and len(name) < 2:
            raise ValidationError('اسم المجموعة يجب أن يكون حرفين على الأقل')
        return name
