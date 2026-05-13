from django import forms
from django.core.exceptions import ValidationError
from .models import Match, MatchPlayerStat
from common.forms import BaseForm


class MatchForm(BaseForm):
    class Meta:
        model = Match
        fields = ['group', 'opponent', 'date', 'time', 'location', 'our_score', 'opponent_score', 'status', 'result', 'notes']
        widgets = {
            'group': forms.Select(attrs={'class': 'form-input'}),
            'opponent': forms.TextInput(attrs={'class': 'form-input', 'placeholder': 'اسم الفريق المنافس'}),
            'date': forms.DateInput(attrs={'class': 'form-input', 'type': 'date'}),
            'time': forms.TimeInput(attrs={'class': 'form-input', 'type': 'time'}),
            'location': forms.TextInput(attrs={'class': 'form-input', 'placeholder': 'ملعب المباراة'}),
            'our_score': forms.NumberInput(attrs={'class': 'form-input', 'min': '0'}),
            'opponent_score': forms.NumberInput(attrs={'class': 'form-input', 'min': '0'}),
            'status': forms.Select(attrs={'class': 'form-input'}),
            'result': forms.Select(attrs={'class': 'form-input'}),
            'notes': forms.Textarea(attrs={'class': 'form-input', 'rows': 3}),
        }

    def clean_our_score(self):
        score = self.cleaned_data.get('our_score')
        if score is not None and score < 0:
            raise ValidationError('الأهداف لا يمكن أن تكون سالبة')
        return score

    def clean_opponent_score(self):
        score = self.cleaned_data.get('opponent_score')
        if score is not None and score < 0:
            raise ValidationError('أهداف المنافس لا يمكن أن تكون سالبة')
        return score

    def clean_opponent(self):
        opponent = self.cleaned_data.get('opponent', '').strip()
        if opponent and len(opponent) < 2:
            raise ValidationError('اسم الفريق المنافس يجب أن يكون حرفين على الأقل')
        return opponent
