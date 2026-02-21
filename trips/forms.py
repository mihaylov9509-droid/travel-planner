from django import forms
from django.core.exceptions import ValidationError
from .models import Trip


class TripCreateForm(forms.ModelForm):
    class Meta:
        model = Trip
        exclude = ('notes',) # показваме как се изключват полета
        labels = {
            'title': 'Trip Title',
            'start_date': 'Start Date',
            'end_date': 'End Date',
            'budget': 'Planned Budget (€)',
            'destination': 'Destination',
        }
        widgets = {
            'start_date': forms.DateInput(attrs={'type': 'date'}),
            'end_date': forms.DateInput(attrs={'type': 'date'}),
        }

    def clean(self):
        cleaned_data = super().clean()
        start = cleaned_data.get('start_date')
        end = cleaned_data.get('end_date')

        if start and end and end < start:
            raise ValidationError("End date cannot be before start date.")

        return cleaned_data


class TripEditForm(forms.ModelForm):
    class Meta:
        model = Trip
        fields = '__all__'
        widgets = {
            'start_date': forms.DateInput(attrs={'type': 'date'}),
            'end_date': forms.DateInput(attrs={'type': 'date'}),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        # Read-only поле (изпитно изискване)
        self.fields['destination'].disabled = True


class TripDeleteForm(forms.ModelForm):
    class Meta:
        model = Trip
        fields = ()

    def save(self, commit=True):
        if commit:
            self.instance.delete()
        return self.instance
