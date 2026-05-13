from django import forms


class LoginForm(forms.Form):
    username = forms.CharField(
        widget=forms.TextInput(attrs={
            'class': 'form-input',
            'placeholder': 'اسم المستخدم',
            'autofocus': True,
            'dir': 'ltr'
        }),
        label='اسم المستخدم',
        max_length=150
    )
    password = forms.CharField(
        widget=forms.PasswordInput(attrs={
            'class': 'form-input',
            'placeholder': 'كلمة المرور',
            'dir': 'ltr'
        }),
        label='كلمة المرور'
    )

    def clean_username(self):
        username = self.cleaned_data.get('username', '').strip()
        return username
