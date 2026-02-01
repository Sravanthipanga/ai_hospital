from django.db import models
from patients.models import Patient
from accounts.models import CustomUser

class LabTest(models.Model):
    patient = models.ForeignKey(Patient, on_delete=models.CASCADE)
    test_name = models.CharField(max_length=100) # e.g., "Complete Blood Count"
    description = models.TextField(blank=True) # e.g., "Check for anemia"
    result = models.TextField() # e.g., "Hemoglobin: 12g/dL..."
    conducted_by = models.ForeignKey(CustomUser, on_delete=models.SET_NULL, null=True) # The logged-in user
    date = models.DateTimeField(auto_now_add=True)
    cost = models.DecimalField(max_digits=10, decimal_places=2, default=0.00)

    def __str__(self):
        return f"{self.test_name} - {self.patient.name}"