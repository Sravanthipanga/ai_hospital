from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from .models import Appointment
from .forms import AppointmentForm
from django.contrib.auth.decorators import login_required

@login_required
def appointment_list(request):
    appointments = Appointment.objects.all().order_by('date', 'time')
    return render(request, 'appointment_list.html', {'appointments': appointments})


from .forms import AppointmentStatusForm
@login_required
def update_appointment(request, pk):
    appointment = get_object_or_404(Appointment, pk=pk)
    
    # Logic to choose the correct base template
    if hasattr(request.user, 'role') and request.user.role == 'doctor':
        base_template = 'base_doctor.html'
    else:
        base_template = 'base.html'
    
    if request.method == 'POST':
        form = AppointmentStatusForm(request.POST, instance=appointment)
        if form.is_valid():
            form.save()
            messages.success(request, f"Appointment status updated to {appointment.status}")
            
            # Redirect back to the correct dashboard
            if request.user.role == 'doctor':
                return redirect('doctor_dashboard')
            return redirect('appointment_list')
    else:
        form = AppointmentStatusForm(instance=appointment)
    
    return render(request, 'update_appointment.html', {
        'form': form, 
        'appointment': appointment,
        'base_template': base_template 
    })


from django.core.mail import send_mail
from django.template.loader import render_to_string  
from django.utils.html import strip_tags             
from django.conf import settings

@login_required
def book_appointment(request):
    if request.method == 'POST':
        form = AppointmentForm(request.POST)
        if form.is_valid():
            appointment = form.save()
            
            # --- NEW EMAIL LOGIC ---
            patient_email = appointment.patient.email
            if patient_email:
                subject = 'Appointment Confirmation - AI Powered Hospital Clinic'
                
                # Context data for the HTML template
                html_message = render_to_string('emails/appointment_confirmation.html', {
                    'patient_name': appointment.patient.name,
                    'doctor_name': str(appointment.doctor),
                    'date': appointment.date,
                    'time': appointment.time,
                })
                
                # Create a plain text version (for old email clients that block HTML)
                plain_message = strip_tags(html_message)
                
                send_mail(
                    subject,
                    plain_message,              # Plain text version
                    settings.EMAIL_HOST_USER,   # From email
                    [patient_email],            # To email
                    html_message=html_message,  # 
                    fail_silently=True,
                )
            # -----------------------

            messages.success(request, "Appointment booked & Confirmation Email sent!")
            return redirect('appointment_list')
    else:
        form = AppointmentForm()
    
    return render(request, 'book_appointment.html', {'form': form})