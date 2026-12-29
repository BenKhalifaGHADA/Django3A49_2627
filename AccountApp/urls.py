
from django.urls import path,re_path
from django.contrib.auth import views as auth_views
from . import views
urlpatterns = [
    path('', views.home, name='home'),
    path('login/', auth_views.LoginView.as_view(template_name='AccountApp/registration/login.html'), name='login'),
    path('logout/', auth_views.LogoutView.as_view(), name='logout'),
   path('bonjour/<str:classe>/',views.bonjour,name='bonjour'),
   path('listMedecin/',views.listMedecin,name='listMedecin'),
   path('medecins/', views.ListMedecinView.as_view(), name='list_medecin'),
   re_path(r'^medecin/(?P<doctor_id>[0-9]+)/$', views.DetailMedecin, name="DetailMedecin"),
   path('patients/', views.ListPatient, name='list_patient'),

]