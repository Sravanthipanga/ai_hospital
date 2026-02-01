from django import forms
from .models import LabTest

class LabTestForm(forms.ModelForm):
    class Meta:
        model = LabTest
        fields = ['patient', 'test_name', 'description', 'result', 'cost']
        widgets = {
            'description': forms.Textarea(attrs={'rows': 2}),
            'result': forms.Textarea(attrs={'rows': 4}),
        }