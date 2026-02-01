from django.shortcuts import render, redirect
from django.contrib import messages
from .models import Patient
from .forms import PatientForm
from django.contrib.auth.decorators import login_required

@login_required
def patient_list(request):
    patients = Patient.objects.all().order_by('-created_at')
    return render(request, 'patient_list.html', {'patients': patients})

@login_required
def add_patient(request):
    if request.method == 'POST':
        form = PatientForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "Patient added successfully!")
            return redirect('patient_list')
    else:
        form = PatientForm()
    
    return render(request, 'add_patient.html', {'form': form})

from django.db.models import Q 

@login_required
def patient_list(request):
    query = request.GET.get('q')
    
    if query:
        # Search by Name OR Phone
        patients = Patient.objects.filter(
            Q(name__icontains=query) | Q(phone__icontains=query)
        ).order_by('-created_at')
    else:
        patients = Patient.objects.all().order_by('-created_at')
        
    return render(request, 'patient_list.html', {'patients': patients})