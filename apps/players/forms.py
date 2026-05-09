from django import forms
from .models import Player

class PlayerForm(forms.ModelForm):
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
