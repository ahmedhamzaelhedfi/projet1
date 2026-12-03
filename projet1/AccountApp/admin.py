from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import User, Doctor, Patient, Speciality
from AppointmentApp.models import Appointment

# Register your models here.
# admin.site.register(User)

@admin.register(User)
class UserAdminPerso(UserAdmin):
    add_fieldsets = UserAdmin.add_fieldsets + (
        ('Information', 
         {'fields': ('email','first_name','last_name')}),
         )

class AppointmentStacked(admin.StackedInline):
    model = Appointment
    extra = 1

class PatientPersoClass(admin.ModelAdmin):
    list_display = (
        'username',
        'first_name',
        'last_name',
        'national_id',
        'phone',
        'birth_date',
        'get_appointments',
    )

    def save_model(self, request, obj, form, change):
        if not change:
            obj.set_password(obj.password)
        super().save_model(request, obj, form, change)


    @admin.display(description='Appointments')
    def get_appointments(self, obj):
        return ', '.join(
            f"{a.doctor.username} ({a.appointment_date:%Y-%m-%d %H:%M})"
            for a in obj.appointments.all()
        ) or '-'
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

    def save_model(self, request, obj, form, change):
        if not change:
            obj.set_password(obj.password)
        super().save_model(request, obj, form, change)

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

