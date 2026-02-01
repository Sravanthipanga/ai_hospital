from django.db import models
from patients.models import Patient
from clinic.models import Service

class Invoice(models.Model):
    PAYMENT_STATUS = (
        ('Unpaid', 'Unpaid'),
        ('Paid', 'Paid'),
    )

    patient = models.ForeignKey(Patient, on_delete=models.CASCADE)
    services = models.ManyToManyField(Service)
    status = models.CharField(max_length=10, choices=PAYMENT_STATUS, default='Unpaid')
    total_amount = models.DecimalField(max_digits=10, decimal_places=2, default=0.00)
    issued_date = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Invoice #{self.id} - {self.patient.name}"