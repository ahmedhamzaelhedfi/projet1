from django.contrib import admin
from .models import User, Doctor, Patient, Speciality
from AppointmentApp.models import Appointment

# Register your models here.
admin.site.register(User)

class AppointmentStacked(admin.StackedInline):
    model = Appointment
    extra = 1


class DoctorPersoClass(admin.ModelAdmin):
    inlines = [AppointmentStacked]
    filter_horizontal = ('specialities',)
    list_display = (
        'username',
        'first_name',
        'last_name',
        'license_number',
        'phone',
        'get_specialities',
        'get_appointments',
    )

    @admin.display(description='Specialities')
    def get_specialities(self, obj):
        return ', '.join(s.name for s in obj.specialities.all()) or '-'

    @admin.display(description='Appointments')
    def get_appointments(self, obj):
        return ', '.join(
            f"{a.patient.username} ({a.appointment_date:%Y-%m-%d %H:%M})"
            for a in obj.appointments.all()
        ) or '-'


admin.site.register(Doctor, DoctorPersoClass)
admin.site.register(Patient)
admin.site.register(Speciality)

