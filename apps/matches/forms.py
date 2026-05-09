from django import forms
from .models import Match, MatchPlayerStat

class MatchForm(forms.ModelForm):
    class Meta:
        model = Match
        fields = ['group', 'opponent', 'date', 'time', 'location', 'our_score', 'opponent_score', 'status', 'result', 'notes']
        widgets = {
            'group': forms.Select(attrs={'class': 'form-select'}),
            'opponent': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'اسم الفريق المنافس'}),
            'date': forms.DateInput(attrs={'class': 'form-control', 'type': 'date'}),
            'time': forms.TimeInput(attrs={'class': 'form-control', 'type': 'time'}),
            'location': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'ملعب المباراة'}),
            'our_score': forms.NumberInput(attrs={'class': 'form-control'}),
            'opponent_score': forms.NumberInput(attrs={'class': 'form-control'}),
            'status': forms.Select(attrs={'class': 'form-select'}),
            'result': forms.Select(attrs={'class': 'form-select'}),
            'notes': forms.Textarea(attrs={'class': 'form-control', 'rows': 3}),
        }
