from django import forms
from django.core.exceptions import ValidationError
from .models import Training
from common.forms import BaseForm


class TrainingForm(BaseForm):
    class Meta:
        model = Training
        fields = ['title', 'group', 'date', 'start_time', 'end_time', 'coach', 'field_name', 'notes']
        widgets = {
            'title': forms.TextInput(attrs={'class': 'form-input', 'placeholder': 'عنوان الحصة التدريبية'}),
            'group': forms.Select(attrs={'class': 'form-input'}),
            'date': forms.DateInput(attrs={'class': 'form-input', 'type': 'date'}),
            'start_time': forms.TimeInput(attrs={'class': 'form-input', 'type': 'time'}),
            'end_time': forms.TimeInput(attrs={'class': 'form-input', 'type': 'time'}),
            'coach': forms.Select(attrs={'class': 'form-input'}),
            'field_name': forms.TextInput(attrs={'class': 'form-input', 'placeholder': 'اسم الملعب'}),
            'notes': forms.Textarea(attrs={'class': 'form-input', 'rows': 3}),
        }

    def clean(self):
        cleaned_data = super().clean()
        start_time = cleaned_data.get('start_time')
        end_time = cleaned_data.get('end_time')

        if start_time and end_time:
            if end_time <= start_time:
                raise ValidationError('وقت النهاية يجب أن يكون بعد وقت البداية')
        return cleaned_data

    def clean_title(self):
        title = self.cleaned_data.get('title', '').strip()
        if title and len(title) < 3:
            raise ValidationError('العنوان يجب أن يكون 3 أحرف على الأقل')
        return title
