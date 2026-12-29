from django.shortcuts import render
from django.http import HttpResponse,Http404
from .models import Doctor,Patient
from django.views.generic import ListView, DetailView
def bonjour(request,classe):
    return HttpResponse(f"Bonjour, bienvenue {classe} !")
# Create your views here.

def listMedecin(request):
    doctors=Doctor.objects.all()
    context= {'doctors': doctors}
    return render(request,'AccountApp/listMedecin.html',context)

def DetailMedecin(request,doctor_id):
    try:
       doctor=Doctor.objects.get(pk=doctor_id)
    except Doctor.DoesNotExist:
        raise Http404("not found")
    context={'doctor':doctor,
            'appointment':doctor.appointments.all()}
    return render(request,'AccountApp/DetailMedecin.html',context)

def ListPatient(request):
    patients = Patient.objects.all()
    return render(request, 'AccountApp/list_patient.html', {'patients': patients})

class ListMedecinView(ListView):
    model = Doctor
    template_name = 'AccountApp/listMedecin.html'
    context_object_name = 'doctors'

