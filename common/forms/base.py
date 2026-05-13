from django import forms
from django.core.exceptions import ValidationError
import re


class BaseForm(forms.ModelForm):
    label_suffix = ''

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for field_name, field in self.fields.items():
            if 'class' not in field.widget.attrs:
                field.widget.attrs['class'] = 'form-input'
            else:
                field.widget.attrs['class'] += ' form-input'

    def clean_full_name(self):
        full_name = self.cleaned_data.get('full_name', '').strip()
        if full_name and len(full_name) < 3:
            raise ValidationError('الاسم يجب أن يكون 3 أحرف على الأقل')
        return full_name

    def clean_phone(self):
        phone = self.cleaned_data.get('phone', '').strip()
        if phone:
            phone = re.sub(r'[\s\-\(\)]', '', phone)
            if not re.match(r'^\+?[0-9]{8,15}$', phone):
                raise ValidationError('رقم الهاتف غير صالح')
        return phone

    def clean_parent_phone(self):
        parent_phone = self.cleaned_data.get('parent_phone', '').strip()
        if parent_phone:
            parent_phone = re.sub(r'[\s\-\(\)]', '', parent_phone)
            if not re.match(r'^\+?[0-9]{8,15}$', parent_phone):
                raise ValidationError('رقم هاتف ولي الأمر غير صالح')
        return parent_phone

    def is_valid_with_errors(self):
        return self.is_valid()

    def add_error_display(self):
        for field, errors in self.errors.items():
            for error in errors:
                self.add_error(field, error)