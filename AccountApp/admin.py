from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import Doctor, Patient, User,Specialty

@admin.register(User)
class CustomUserAdmin(UserAdmin):
    #Formulaire de création d'un utilisateur 
    #username+mot de passe haché (crypté)
    #+identité
    add_fieldsets=UserAdmin.add_fieldsets+(
      ("Informations personnelles",{
          "classes": ("wide",),
          "fields":("first_name","last_name","email"),
      }),
    )

@admin.register(Specialty)
class SpecialityAdmin(admin.ModelAdmin):
    list_display = ('name',)
    search_fields = ('name',)
    ordering = ('name',)

# Register your models here.
@admin.register(Doctor)
class DoctorAdmin(admin.ModelAdmin):
    ordering=('last_name',)
    list_display=('last_name','first_name','phone','licence_number',)
    search_fields=('last_name','phone','licence_number',)
    list_filter=('specialities','last_name',)
    filter_horizontal=('specialities',)
    list_per_page=5
    fieldsets=(
        ("Informations personnelles",{"fields":("username","first_name","last_name","email")}),
        ("Médecin",{"fields":("licence_number","phone","specialities")}),
    )
    def get_readonly_fields(self,request,obj=None):
        return ("licence_number",) if obj else ()
        
@admin.register(Patient)
class PatientAdmin(admin.ModelAdmin):
    ordering=('last_name',)
    list_display=('last_name','first_name','phone','national_id','birth_date')
    search_fields=('last_name','phone','national_id')
    list_per_page=5
    fieldsets=(
        ("Informations personnelles",{"fields":("username","first_name","last_name","email")}),
        ("Patient",{"fields":("national_id","phone","birth_date")}),
    )
