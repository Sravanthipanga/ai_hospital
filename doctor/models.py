from django.db import models
from accounts.models import CustomUser
from clinic.models import Department

class Doctor(models.Model):
    user = models.OneToOneField(CustomUser, on_delete=models.CASCADE)
    department = models.ForeignKey(Department, on_delete=models.SET_NULL, null=True)
    specialization = models.CharField(max_length=200)
    visit_fee = models.DecimalField(max_digits=10, decimal_places=2, default=0.00)
    education = models.CharField(max_length=200, blank=True)
    
    def __str__(self):
        return f"Dr. {self.user.get_full_name()}"

from django.db import models
from appointments.models import Appointment

class Prescription(models.Model):
    appointment = models.OneToOneField(Appointment, on_delete=models.CASCADE)
    medicine_details = models.TextField(help_text="Enter medicine name, dosage, and frequency")
    instructions = models.TextField(blank=True, help_text="e.g., Take after food, avoid dairy")
    date = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Rx for {self.appointment.patient.name}"