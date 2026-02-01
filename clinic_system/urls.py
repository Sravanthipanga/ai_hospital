from django.contrib import admin
from django.urls import path
from accounts.views import *
from clinic.views import *
from doctor.views import *
from patients.views import *
from appointments.views import *
from billing.views import *
from lab.views import *

urlpatterns = [
    # We keep the default admin for emergency/developer use
    path('django-admin/', admin.site.urls),
    
    # Custom Routes
    # Public Pages
    path('', home, name='home'),           
    path('about/', about, name='about'),
    path('contact/', contact, name='contact'),

    # Authentication
    path('login/', login_view, name='login'), 
    path('logout/', logout_view, name='logout'),

    path('dashboard/', admin_dashboard, name='admin_dashboard'),
    path('add_doctor/', add_doctor, name='add_doctor'),
    path('patients/', patient_list, name='patient_list'),
    path('add_patient/', add_patient, name='add_patient'),
    path('appointments/', appointment_list, name='appointment_list'),
    path('book_appointment/', book_appointment, name='book_appointment'),
    path('appointment/<int:pk>/update/', update_appointment, name='update_appointment'),
    path('invoices/', invoice_list, name='invoice_list'),
    path('create_invoice/', create_invoice, name='create_invoice'),
    path('invoice/<int:pk>/', invoice_detail, name='invoice_detail'),
    # Department URLs
    path('departments/', department_list, name='department_list'),
    path('add_department/', add_department, name='add_department'),
    
    # Service URLs
    path('services/', service_list, name='service_list'),
    path('add_service/', add_service, name='add_service'),
    path('lab_tests/', lab_test_list, name='lab_test_list'),
    path('add_lab_test/', add_lab_test, name='add_lab_test'),

    path('doctor_dashboard/', doctor_dashboard, name='doctor_dashboard'),
    path('my_appointments/', doctor_appointments, name='doctor_appointments'),
    path('my_patients/', doctor_patient_list, name='doctor_patient_list'),
    path('patient_history/<int:pk>/', patient_history, name='patient_history'),
    path('add_prescription/<int:appointment_id>/', add_prescription, name='add_prescription'),
    path('prescription/<int:pk>/', prescription_detail, name='prescription_detail'),
    path('reports/', generate_report, name='generate_report'),
    path('predict_risk/', predict_heart_risk, name='predict_heart_risk'),
    path('doctors/', doctor_list, name='doctor_list'),

]