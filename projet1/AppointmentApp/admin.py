from datetime import timedelta
from django.contrib import admin
from django.utils import timezone
from .models import Appointment
# Register your models here.
#admin.site.register(Appointment)


class dateAppointmentFilter(admin.SimpleListFilter):
    title = 'Date de rendez-vous'
    parameter_name = 'appointment_date'

    def lookups(self, request, model_admin):
        return (
            ('today', 'Today'),
            ('upcoming', 'Upcoming app'),
            ('week', 'This week'),
        )

    def queryset(self, request, queryset):
        today = timezone.localdate()
        if self.value() == 'today':
            return queryset.filter(appointment_date__date=today)
        if self.value() == 'upcoming':
            return queryset.filter(appointment_date__date__gt=today)
        if self.value() == 'week':
            start = today - timedelta(days=today.weekday())
            end = start + timedelta(days=6)
            return queryset.filter(appointment_date__date__range=(start, end))
        return queryset


@admin.action(description='Confirmer les rendez-vous sélectionnés')
def confirmed_appointments(modeladmin, request, queryset):
    queryset.update(status="confirmed")


@admin.register(Appointment)
class AppointmentAdmin(admin.ModelAdmin):
    actions = [confirmed_appointments]
    list_display = ('id', 'reason', 'status', 'duration', 'appointment_date', 'doctor', 'patient')
    list_filter = ('status', 'doctor', 'patient', dateAppointmentFilter)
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
    

