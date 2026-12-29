from django.shortcuts import render,redirect
from django.http import HttpResponse,Http404
from .models import Doctor,Patient
from django.views.generic import ListView
from django.contrib.auth.decorators import login_required
from django.contrib.auth.mixins import LoginRequiredMixin
def bonjour(request,classe):
    return HttpResponse(f"Bonjour, bienvenue {classe} !")
# Create your views here.

def listMedecin(request):
    doctors=Doctor.objects.all()
    context= {'doctors': doctors}
    return render(request,'AccountApp/listMedecin.html',context)


 
class ListMedecinView(LoginRequiredMixin, ListView):
    model = Doctor
    template_name = 'AccountApp/list_medecin.html'
    context_object_name = 'doctors'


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

@login_required
def home(request):
    user = request.user
    if hasattr(user, 'patient'):
        return redirect('mes_rdv', patient_id=user.pk)
    if hasattr(user, 'doctor'):
        return redirect('DetailMedecin', doctor_id=user.pk)
    if user.is_staff:
        return redirect('list_patient')
    return redirect('list_medecin')

