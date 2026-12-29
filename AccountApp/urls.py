
from django.urls import path,re_path
from . import views
urlpatterns = [
   path('bonjour/<str:classe>/',views.bonjour,name='bonjour'),
   path('listMedecin/',views.listMedecin,name='listMedecin'),
   path('medecins/', views.ListMedecinView.as_view(), name='list_medecin'),
   re_path('r^medecin(?P<doctor_id>[0-9]+/$)',views.DetailMedecin,name="DetailMedecin"),
   path('patients/', views.ListPatient, name='list_patient'),

]