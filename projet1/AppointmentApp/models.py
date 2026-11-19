from django.db import models
from AccountApp.models import Doctor
from AccountApp.models import Patient

# Create your models here.
class Appointment(models.Model):
    reason = models.TextField()
    prescription= models.FileField(
        blank=True, null=True, upload_to='prescriptions/'
    )
    class status(models.Textfield):
        
        PENDING = 'pending', 'en attente'
        CONFIRMED = 'confirmed', 'Confirmée'
        CANCELLED = 'cancelled', 'annulée'
    status = models.CharField(max_length=10, choices=status.choices, default='pending')
    
    duration=models.PositiveIntegerField(default=30)
    created_at=models.DateTimeField(auto_now_add=True)
    updated_at=models.DateTimeField(auto_now=True)
    appointment_date=models.DateTimeField()
    doctor = models.ForeignKey(Doctor,on_delete=models.CASCADE,related_name="appointments")
    patient=models.ForeignKey(Patient,on_delete=models.CASCADE,related_name="appointments")
     


