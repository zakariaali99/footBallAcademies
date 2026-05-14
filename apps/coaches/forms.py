from django import forms
from django.contrib.auth import get_user_model
from django.core.validators import MinLengthValidator

User = get_user_model()


class CoachForm(forms.ModelForm):
    password = forms.CharField(
        widget=forms.PasswordInput(),
        required=False,
        validators=[MinLengthValidator(6, 'كلمة المرور يجب أن تكون 6 أحرف على الأقل')]
    )

    class Meta:
        model = User
        fields = ['username', 'first_name', 'last_name', 'email', 'phone', 'avatar']

    def save(self, commit=True):
        user = super().save(commit=False)
        user.role = 'coach'
        password = self.cleaned_data.get('password')
        if password:
            user.set_password(password)
        if commit:
            user.save()
        return user
