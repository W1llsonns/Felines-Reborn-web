from django  import forms
from . import models

class MapForm(forms.ModelForm):
    class Meta:
        model = models.Map
        fields = ['name', 'description', 'est_release']