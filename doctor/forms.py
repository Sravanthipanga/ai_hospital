from django import forms
from accounts.models import CustomUser
from .models import Doctor

class DoctorUserForm(forms.ModelForm):
    password = forms.CharField(widget=forms.PasswordInput)
    
    class Meta:
        model = CustomUser
        fields = ['first_name', 'last_name', 'username', 'email', 'password', 'phone', 'address', 'profile_pic']

class DoctorProfileForm(forms.ModelForm):
    class Meta:
        model = Doctor
        fields = ['department', 'specialization', 'visit_fee', 'education']

from django import forms
from .models import Prescription

class PrescriptionForm(forms.ModelForm):
    class Meta:
        model = Prescription
        fields = ['medicine_details', 'instructions']
        widgets = {
            'medicine_details': forms.Textarea(attrs={'rows': 4, 'placeholder': 'Paracetamol 500mg - 1-0-1\nAmoxicillin 250mg - 1-0-0'}),
            'instructions': forms.Textarea(attrs={'rows': 2}),
        }

class HeartRiskForm(forms.Form):
    age = forms.IntegerField(label="Age", widget=forms.NumberInput(attrs={'class': 'form-control'}))
    sex = forms.ChoiceField(label="Sex", choices=[(1, 'Male'), (0, 'Female')], widget=forms.Select(attrs={'class': 'form-select'}))
    trestbps = forms.IntegerField(label="Resting Blood Pressure (mm Hg)", widget=forms.NumberInput(attrs={'class': 'form-control'}))
    chol = forms.IntegerField(label="Cholesterol (mg/dl)", widget=forms.NumberInput(attrs={'class': 'form-control'}))