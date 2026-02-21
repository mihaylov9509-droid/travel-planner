from django import forms
from .models import Destination


class DestinationCreateForm(forms.ModelForm):
    class Meta:
        model = Destination
        fields = '__all__'
        labels = {
            'name': 'Destination Name',
            'country': 'Country',
            'best_season': 'Best Season to Visit',
        }
        help_texts = {
            'description': 'Optional short description of the destination.',
        }



class DestinationEditForm(forms.ModelForm):
    class Meta:
        model = Destination
        fields = '__all__'


class DestinationDeleteForm(forms.ModelForm):
    class Meta:
        model = Destination
        fields = ()

    def save(self, commit=True):
        if commit:
            self.instance.delete()
        return self.instance