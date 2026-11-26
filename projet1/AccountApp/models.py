from django.db import models  # pyright: ignore[reportMissingModuleSource]
from django.core.validators import MinLengthValidator, MaxLengthValidator, RegexValidator  # pyright: ignore[reportMissingModuleSource]
from django.contrib.auth.models import AbstractUser  # pyright: ignore[reportMissingModuleSource]
from django.utils import timezone  # pyright: ignore[reportMissingModuleSource]
from django.core.exceptions import ValidationError  # pyright: ignore[reportMissingModuleSource]

# Create your models here.
class User(AbstractUser):
    user_id = models.CharField(primary_key=True, max_length=255)
    pass
class Speciality(models.Model):
    name = models.CharField(max_length=255)
    description = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    class Meta:
        verbose_name_plural = "Specialities"
        verbose_name = "Speciality"

    def __str__(self):
        return self.name

class Doctor(User):
    license_number = models.CharField(max_length=6, unique=True, validators= [MinLengthValidator(6), MaxLengthValidator(6)])
    phone = models.CharField(max_length=8)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    specialities=models.ManyToManyField(
        Speciality,related_name="doctors",      
    ) 
    class Meta:
        verbose_name_plural = "Doctors"
        verbose_name = "Doctor"

number_validator = RegexValidator(
    regex=r'^\d{8}$',
    message='National ID must be 8 digits long.'
)
def validate_birth_date(value):
    if value > timezone.localdate():
        raise ValidationError('Birth date cannot be in the future.')
    
class Patient(User):
    national_id = models.CharField(max_length=8, unique=True, validators=[number_validator])
    phone = models.CharField(max_length=8, validators=[number_validator])
    birth_date = models.DateField(validators=[validate_birth_date])
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name_plural = "Patients"
        verbose_name = "Patient"
    

  
