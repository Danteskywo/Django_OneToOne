from django import forms
from .models import Lock, Key, Color


class LockForm(forms.ModelForm):
    class Meta:
        model = Lock
        fields = ['name']

class KeyForm(forms.ModelForm):
    COLOR_CHOICES = [
        ('red', 'Красный'),
        ('green', 'Зеленый'),
        ('blue', 'Синий'),
    ]
    color = forms.ChoiceField(choices=COLOR_CHOICES)
    class Meta:
        model = Key
        fields = ['color']

class DateForm(forms.Form):
    date = forms.DateField(widget=forms.SelectDateWidget())

