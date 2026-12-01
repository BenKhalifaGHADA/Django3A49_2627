from django.contrib import admin

from .models import Appointment

# Register your models here.
@admin.register(Appointment)
class AppointmentAdmin(admin.ModelAdmin):
   list_display = ('doctor', 'patient', 'appointment_date','status')
   list_filter = ('status', 'doctor', 'patient')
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
   