from django.contrib import admin
from .models import Appointment
# Register your models here.
#admin.site.register(Appointment)

@admin.action(description='Confirmer les rendez-vous sélectionnés')
def confirmed_appointments(modeladmin, request, queryset):
    queryset.update(status="confirmed")

@admin.register(Appointment)
class AppointmentAdmin(admin.ModelAdmin):
    actions = [confirmed_appointments]
    list_display = ('id', 'reason', 'status', 'duration', 'appointment_date', 'doctor', 'patient')
    list_filter = ('status', 'doctor', 'patient')
    search_fields = ('reason', 'doctor__username', 'patient__username')
    list_editable = ('status', 'duration', 'appointment_date')
    ordering = ('-appointment_date',)
    fieldsets = (
        ('description', {'fields': ('reason', 'prescription', 'status')}),
        ('date+durations', {'fields': ('appointment_date', 'duration')}),
        ('patients/doctors', {'fields': ('doctor', 'patient')}),
        ('planification', {'fields': ('created_at', 'updated_at')}),
    )
    readonly_fields = ('created_at', 'updated_at')