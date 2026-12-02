from django import forms
from .models import Trip, Activity


class TripForm(forms.ModelForm):
    class Meta:
        model = Trip
        fields = ['destination', 'start_date']


class ActivityForm(forms.ModelForm):
    class Meta:
        model = Activity
        fields = ['name', 'is_done']
