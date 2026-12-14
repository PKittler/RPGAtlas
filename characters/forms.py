from django import forms

from .models import Character


class CharacterForm(forms.ModelForm):
    class Meta:
        model = Character
        fields = ['name', 'description', 'avatar_image']
        labels = {
            'name': 'Name',
            'description': 'Beschreibung',
            'avatar_image': 'Avatar-Bild (optional)',
        }
        widgets = {
            'description': forms.Textarea(attrs={'rows': 4}),
        }
