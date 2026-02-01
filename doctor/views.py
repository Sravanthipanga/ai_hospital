from django.shortcuts import render, redirect
from django.contrib import messages
from .forms import DoctorUserForm, DoctorProfileForm
from .models import Doctor

def add_doctor(request):
    if request.method == 'POST':
        user_form = DoctorUserForm(request.POST, request.FILES)
        profile_form = DoctorProfileForm(request.POST)
        
        if user_form.is_valid() and profile_form.is_valid():
            # 1. Save the User
            user = user_form.save(commit=False)
            user.set_password(user_form.cleaned_data['password']) # Hash the password
            user.role = 'doctor'
            user.save()
            
            # 2. Save the Doctor Profile linked to that User
            doctor = profile_form.save(commit=False)
            doctor.user = user
            doctor.save()
            
            messages.success(request, "Doctor added successfully!")
            return redirect('admin_dashboard')
    else:
        user_form = DoctorUserForm()
        profile_form = DoctorProfileForm()
    
    return render(request, 'add_doctor.html', {
        'user_form': user_form, 
        'profile_form': profile_form
    })


from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from appointments.models import Appointment
from patients.models import Patient
from .models import Doctor
import datetime

@login_required
def doctor_dashboard(request):
    # Ensure the user is actually a doctor
    if request.user.role != 'doctor':
        return redirect('login')
    
    # Get the Doctor profile linked to the logged-in user
    doctor = request.user.doctor 
    
    # Filter appointments for THIS doctor only
    today = datetime.date.today()
    todays_appointments = Appointment.objects.filter(doctor=doctor, date=today)
    pending_count = Appointment.objects.filter(doctor=doctor, status='Pending').count()
    completed_count = Appointment.objects.filter(doctor=doctor, status='Completed').count()

    context = {
        'todays_appointments': todays_appointments,
        'pending_count': pending_count,
        'completed_count': completed_count,
    }
    return render(request, 'doctor/dashboard.html', context)

@login_required
def doctor_appointments(request):
    doctor = request.user.doctor
    # Show all appointments for this doctor, ordered by date
    appointments = Appointment.objects.filter(doctor=doctor).order_by('date')
    return render(request, 'doctor/my_appointments.html', {'appointments': appointments})

@login_required
def doctor_patient_list(request):
    # Show patients who have ever had an appointment with this doctor
    doctor = request.user.doctor
    patients = Patient.objects.filter(appointment__doctor=doctor).distinct()
    return render(request, 'doctor/my_patients.html', {'patients': patients})


from lab.models import LabTest # Import this at the top

@login_required
def patient_history(request, pk):
    # Ensure the user is a doctor
    if request.user.role != 'doctor':
        return redirect('login')
        
    patient = get_object_or_404(Patient, pk=pk)
    
    # Get all past appointments for this patient
    appointments = Appointment.objects.filter(patient=patient).order_by('-date')
    
    # Get all lab reports for this patient
    lab_tests = LabTest.objects.filter(patient=patient).order_by('-date')
    
    context = {
        'patient': patient,
        'appointments': appointments,
        'lab_tests': lab_tests
    }
    return render(request, 'doctor/patient_history.html', context)

from .models import Prescription
from .forms import PrescriptionForm

@login_required
def add_prescription(request, appointment_id):
    appointment = get_object_or_404(Appointment, pk=appointment_id)
    
    if request.method == 'POST':
        form = PrescriptionForm(request.POST)
        if form.is_valid():
            prescription = form.save(commit=False)
            prescription.appointment = appointment
            prescription.save()
            
            # Auto-mark appointment as completed
            appointment.status = 'Completed'
            appointment.save()
            
            messages.success(request, "Prescription added successfully!")
            return redirect('doctor_dashboard')
    else:
        form = PrescriptionForm()
    
    return render(request, 'doctor/add_prescription.html', {'form': form, 'appointment': appointment})


@login_required
def prescription_detail(request, pk):
    # Fetch prescription by its ID
    prescription = get_object_or_404(Prescription, pk=pk)
    return render(request, 'doctor/prescription_detail.html', {'prescription': prescription})

import joblib
import os
from django.conf import settings
from .forms import HeartRiskForm # Add this import

@login_required
def predict_heart_risk(request):
    risk_score = None
    risk_label = None

    if request.method == 'POST':
        form = HeartRiskForm(request.POST)
        if form.is_valid():
            # Get data from form
            age = form.cleaned_data['age']
            sex = int(form.cleaned_data['sex'])
            trestbps = form.cleaned_data['trestbps']
            chol = form.cleaned_data['chol']

            # Load the model
            model_path = os.path.join(settings.BASE_DIR, 'ml_models/heart_model.pkl')
            model = joblib.load(model_path)

            # Predict Probability
            # The model expects [[age, sex, trestbps, chol]]
            prediction_prob = model.predict_proba([[age, sex, trestbps, chol]])
            
            # The probability of class 1 (Disease) is at index 1
            risk_score = round(prediction_prob[0][1] * 100, 2)
            
            if risk_score < 30:
                risk_label = "Low Risk"
            elif risk_score < 70:
                risk_label = "Moderate Risk"
            else:
                risk_label = "High Risk"

    else:
        form = HeartRiskForm()

    return render(request, 'doctor/predict_risk.html', {
        'form': form, 
        'risk_score': risk_score, 
        'risk_label': risk_label
    })

@login_required
def doctor_list(request):
    # Get all doctors ordered by their department
    doctors = Doctor.objects.all().order_by('department')
    return render(request, 'doctor_list.html', {'doctors': doctors})