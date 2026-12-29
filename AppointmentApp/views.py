from django.http import Http404
from django.shortcuts import get_object_or_404,redirect, render
from django.views.generic import DetailView,CreateView,UpdateView,DeleteView
from AccountApp.models import Patient
from .models import Status
from django.views.decorators.http import require_POST
from django.urls import reverse_lazy
from django.contrib.auth.mixins import LoginRequiredMixin, UserPassesTestMixin
from django.urls import reverse

 
from .models import Appointment
def MesRdv(request, patient_id):
    try:
        patient = Patient.objects.get(pk=patient_id)
    except Patient.DoesNotExist:
        raise Http404("Ce patient n'existe pas.")
    appointments = Appointment.objects.filter(patient=patient).order_by('appointment_date')
    context = {'patient': patient, 'appointments': appointments}
    return render(request, 'AppointmentApp/mes_rdv.html', context)

def DetailRdv(request, patient_id, rdv_id):
    try:
        rdv = Appointment.objects.get(pk=rdv_id, patient_id=patient_id)
    except Appointment.DoesNotExist:
        raise Http404("Ce rendez-vous n'existe pas pour ce patient.")
    return render(request, 'AppointmentApp/detail_rdv.html', {'rdv': rdv})

#Sans filtre
# class DetailRdvView(DetailView):
#     model = Appointment
#     template_name = 'AppointmentApp/detail_rdv.html'
#     context_object_name = 'rdv'

#avec filtre
class DetailRdvView(LoginRequiredMixin, DetailView):
    model = Appointment
    template_name = 'AppointmentApp/detail_rdv.html'
    context_object_name = 'rdv'
 
    def get_queryset(self):
        return Appointment.objects.filter(patient_id=self.request.user.pk)


#Sans filtre
# class PrendreRdv(CreateView):
#     model = Appointment
#     fields = ['doctor', 'appointment_date', 'reason']
 
#     def form_valid(self, form):
#         form.instance.patient = get_object_or_404(Patient, pk=self.kwargs['patient_id'])
#         return super().form_valid(form)

#avec filtre
class PrendreRdv(LoginRequiredMixin, UserPassesTestMixin, CreateView):
    model = Appointment
    fields = ['doctor', 'appointment_date', 'reason']
 
    def test_func(self):
        user = self.request.user
        return user.pk == self.kwargs['patient_id'] and hasattr(user, 'patient')
 
    def form_valid(self, form):
        form.instance.patient = self.request.user.patient
        return super().form_valid(form)
 
    def get_success_url(self):
        return reverse('mes_rdv', args=[self.request.user.pk])

#Sans filtre
# class UpdateRdv(UpdateView):
#     queryset = Appointment.objects.filter(status=Status.PENDING)
#     fields = ['appointment_date', 'reason']

#avec filtre
class UpdateRdv(LoginRequiredMixin, UpdateView):
    fields = ['appointment_date', 'reason']
 
    def get_queryset(self):
        return Appointment.objects.filter(
            patient_id=self.request.user.pk,
            status=Appointment.Status.PENDING,
        )
 
    def get_success_url(self):
        return reverse('mes_rdv', args=[self.request.user.pk])

@require_POST
def AnnulerRdv(request, patient_id, rdv_id):
    rdv = get_object_or_404(Appointment, pk=rdv_id, patient_id=patient_id)
    rdv.status = Status.REJECTED
    rdv.save(update_fields=['status', 'updated_at'])
    return redirect('mes_rdv', patient_id=patient_id)

#sans filtre
# class DeleteRdv(DeleteView):
#     model = Appointment
#     success_url = reverse_lazy('list_patient')

#avec filtre
class DeleteRdv(LoginRequiredMixin, DeleteView):
    model = Appointment
 
    def get_queryset(self):
        return Appointment.objects.filter(patient_id=self.request.user.pk)
 
    def get_success_url(self):
        return reverse('mes_rdv', args=[self.request.user.pk])
