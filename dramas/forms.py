from django import forms
from .models import Drama


class DramaForm(forms.ModelForm):

    class Meta:
        model = Drama
        fields = [
            'title',
            'genre',
            'status',
            'rating',
            'poster',
            'last_watched_at'
        ]

        widgets = {
            'last_watched_at': forms.DateInput(
                attrs={'type': 'date'}
            )
        }