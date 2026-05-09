from django import forms
from .models import Group
from django.contrib.auth import get_user_model

User = get_user_model()

class GroupForm(forms.ModelForm):
    class Meta:
        model = Group
        fields = ['name', 'age_from', 'age_to', 'coach', 'description', 'is_active']
        widgets = {
            'name': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'اسم المجموعة'}),
            'age_from': forms.NumberInput(attrs={'class': 'form-control', 'placeholder': 'من'}),
            'age_to': forms.NumberInput(attrs={'class': 'form-control', 'placeholder': 'إلى'}),
            'coach': forms.Select(attrs={'class': 'form-select'}),
            'description': forms.Textarea(attrs={'class': 'form-control', 'rows': 3}),
            'is_active': forms.CheckboxInput(attrs={'class': 'form-check-input'}),
        }

    def clean(self):
        cleaned_data = super().clean()
        age_from = cleaned_data.get('age_from')
        age_to = cleaned_data.get('age_to')

        if age_from is not None and age_to is not None:
            if age_from > age_to:
                raise forms.ValidationError("العمر الأدنى يجب أن يكون أقل من أو يساوي العمر الأعلى.")
        return cleaned_data
