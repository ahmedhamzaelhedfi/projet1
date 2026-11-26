from django.db import models  # pyright: ignore[reportMissingModuleSource]
from django.utils import timezone  # pyright: ignore[reportMissingModuleSource]
from AccountApp.models import Doctor
from AccountApp.models import Patient
from django.core.exceptions import ValidationError  # pyright: ignore[reportMissingModuleSource]

# Create your models here.
class Appointment(models.Model):
    reason = models.TextField()
    prescription= models.FileField(
        blank=True, null=True, upload_to='prescriptions/'
    )
    

    class Status(models.TextChoices):
        PENDING = 'pending', 'en attente'
        CONFIRMED = 'confirmed', 'Confirmée'
        CANCELLED = 'cancelled', 'annulée'
    status = models.CharField(max_length=10, choices=Status.choices, default=Status.PENDING)
    
    duration=models.PositiveIntegerField(default=30)
    created_at=models.DateTimeField(auto_now_add=True)
    updated_at=models.DateTimeField(auto_now=True)
    appointment_date=models.DateTimeField()
    doctor = models.ForeignKey(Doctor,on_delete=models.CASCADE,related_name="appointments")
    patient=models.ForeignKey(Patient,on_delete=models.CASCADE,related_name="appointments")

    def clean(self):
        modified_date=self._state.adding or (
            Appointment.objects.filter(
                pk=self.pk,appointment_date=self.appointment_date
            ).exists()
        )
        if modified_date and self.appointment_date <= timezone.now():
            raise ValidationError("la date du rdv doit être supérieure à la date d'aujourd'hui")
        

    class Meta:
        ordering = ['-appointment_date']
        constraints = [
            models.UniqueConstraint(fields=['doctor', 'appointment_date'], name='unicité_patient_doctor_date ' 
        ,violation_error_message = "Un rendez-vous existe déjà pour ce médecin à cette date et heure.")
        ]

    def __str__(self):
        return f"Rendez-vous du patient {self.patient.username} avec le médecin {self.doctor.username} le {self.appointment_date}"


