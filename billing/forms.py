from django import forms
from .models import Invoice
from clinic.models import Service

class InvoiceForm(forms.ModelForm):
    # Use a checkbox list for services so multiple can be selected
    services = forms.ModelMultipleChoiceField(
        queryset=Service.objects.all(),
        widget=forms.CheckboxSelectMultiple
    )

    class Meta:
        model = Invoice
        fields = ['patient', 'services', 'status']