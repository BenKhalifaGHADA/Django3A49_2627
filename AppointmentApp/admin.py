from django.contrib import admin
from django.utils import timezone
from datetime import timedelta
from .models import Appointment,Status

# Register your models here.
class AppointmentDateFilter(admin.SimpleListFilter):
    title = "Date de rendez-vous"
    parameter_name = "appointment_date"

    def lookups(self, request, model_admin):
        return [
            ("today", "Aujourd'hui"),
            ("week", "Cette semaine"),
            ("Upcoming", "A venir"),
        ]
    def queryset(self,request,queryset):
        today=timezone.now()
        if self.value()=='today': 
            return queryset.filter(appointment_date__date=today)
        elif self.value()=='week':
            start=today-timedelta(days=today.weekday())
            end=start-timedelta(days=7)
            return queryset.filter(
                appointment_date__date__gt=start,
                appointment_date__date__lt=end
            )
        elif self.value()=='Upcoming':
            return queryset.filter(appointment_date__date__gt=timezone.now())
        return queryset

@admin.register(Appointment)
class AppointmentAdmin(admin.ModelAdmin):
   
   list_display = ('doctor', 'patient', 'appointment_date','status')
   list_filter = ('status', 'doctor', 'patient',AppointmentDateFilter)
   search_fields=(
      'patient__first_name',
      'doctor__first_name',
      'patient__national_id',
      'doctor__license_number',
   )
   ordering = ('-appointment_date',)
   list_per_page = 5
   readonly_fields = ('created_at', 'updated_at')
   fieldsets=(
         ("Participants",{"fields":("doctor","patient")}),
         ("Planification",{"fields":("appointment_date","duration","status")}),
         ("Dossier",{"fields":("reason","prescription")}),
         ("Dates",{"fields":("created_at","updated_at")}),
      )
   actions=['confirm_appointment','cancel_appointment']
   @admin.action(description="Confirmer les rendez-vous sélectionnés", permissions=["change"])
   def confirm_appointment(self, request, queryset):
    n = queryset.update(status=Status.ACCEPTED)
    self.message_user(request, f"{n} rendez-vous confirmé(s).")

   @admin.action(description="Annuler les rendez-vous sélectionnés", permissions=["change"])
   def cancel_appointment(self, request, queryset):
    n = queryset.update(status=Status.REJECTED)
    self.message_user(request, f"{n} rendez-vous annulé(s).")