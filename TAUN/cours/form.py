from django import forms
from .models import cours
class coursForms(forms.ModelForm):
    class Meta:
        model=cours
        fields='__all__'