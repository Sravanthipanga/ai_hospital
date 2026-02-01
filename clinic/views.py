from django.shortcuts import render, redirect
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from .models import Department, Service
from .forms import DepartmentForm, ServiceForm

from patients.models import Patient
from doctor.models import Doctor
from appointments.models import Appointment
from billing.models import Invoice

@login_required(login_url='login')
def admin_dashboard(request):
    # Calculate Total Income
    total_income = sum(inv.total_amount for inv in Invoice.objects.filter(status='Paid'))
    
    context = {
        'total_patients': Patient.objects.count(),
        'total_doctors': Doctor.objects.count(),
        'total_appointments': Appointment.objects.count(),
        'total_income': total_income,
        'recent_appointments': Appointment.objects.order_by('-created_at')[:5]
    }
    return render(request, 'dashboard.html', context)

# --- Department Views ---
@login_required
def department_list(request):
    departments = Department.objects.all()
    return render(request, 'clinic/department_list.html', {'departments': departments})

@login_required
def add_department(request):
    if request.method == 'POST':
        form = DepartmentForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "Department added successfully!")
            return redirect('department_list')
    else:
        form = DepartmentForm()
    return render(request, 'clinic/add_department.html', {'form': form})

# --- Service Views ---
@login_required
def service_list(request):
    services = Service.objects.all()
    return render(request, 'clinic/service_list.html', {'services': services})

@login_required
def add_service(request):
    if request.method == 'POST':
        form = ServiceForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "Service added successfully!")
            return redirect('service_list')
    else:
        form = ServiceForm()
    return render(request, 'clinic/add_service.html', {'form': form})

from .forms import DateRangeForm
from billing.models import Invoice
from appointments.models import Appointment
from django.db.models import Sum

@login_required
def generate_report(request):
    report_data = None
    total_income = 0
    total_appointments = 0

    if request.method == 'POST':
        form = DateRangeForm(request.POST)
        if form.is_valid():
            start = form.cleaned_data['start_date']
            end = form.cleaned_data['end_date']

            # Filter Data
            invoices = Invoice.objects.filter(issued_date__date__range=[start, end], status='Paid')
            appointments = Appointment.objects.filter(date__range=[start, end])

            # Calculate Totals
            total_income = invoices.aggregate(Sum('total_amount'))['total_amount__sum'] or 0
            total_appointments = appointments.count()
            
            report_data = {
                'start': start,
                'end': end,
                'invoices': invoices,
                'appointments': appointments,
            }
    else:
        form = DateRangeForm()

    return render(request, 'clinic/reports.html', {
        'form': form,
        'report_data': report_data,
        'total_income': total_income,
        'total_appointments': total_appointments
    })

# clinic/views.py

def home(request):
    # Fetch first 4 doctors to show on homepage
    doctors = Doctor.objects.all().order_by('?')[:4] 
    
    return render(request, 'landing_page.html', {
        'doctors': doctors
    })
def about(request):
    return render(request, 'about.html')

def contact(request):
    return render(request, 'contact.html')