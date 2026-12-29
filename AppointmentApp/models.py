from django.db import models
from django.core.validators import FileExtensionValidator, MinLengthValidator,RegexValidator 
from django.utils import timezone
from django.core.exceptions import ValidationError
from django.urls import reverse

# Create your models here.
class Status(models.TextChoices):
    PENDING='Pending','en attente'
    ACCEPTED='Accepted', 'accepté'
    REJECTED='Rejected','rejeté'
class Appointment(models.Model):
    reason=models.TextField()
    prescription=models.FileField(upload_to='prescriptions/',
                                  blank=True,
                                  validators=[FileExtensionValidator
                                              (allowed_extensions=['pdf'])])
    status=models.CharField(max_length=10,choices=Status.choices,default=Status.PENDING)
    duration=models.PositiveBigIntegerField(default=30)
    created_at=models.DateTimeField(auto_now_add=True)
    updated_at=models.DateTimeField(auto_now=True)

    #Les relations
    doctor=models.ForeignKey(
        'AccountApp.Doctor',
        on_delete=models.CASCADE,
        related_name='appointments',
    )
    patient=models.ForeignKey(
            'AccountApp.Patient',
            on_delete=models.CASCADE,
            related_name='appointments',
        )
    appointment_date=models.DateTimeField()
    def clean(self):
        super().clean()
        if self.appointment_date < timezone.now():
            raise ValidationError("La date du rendez-vous ne peut pas être dans le passé.")
    # def get_absolute_url(self):
    #     return reverse('detail_rdv', args=[self.patient_id, self.pk])
    def get_absolute_url(self):
        return reverse('detail_rdv_generique', args=[self.pk])


class Meta:
    ordering=['appointment_date']
    constraints=[
        models.UniqueConstraint(fields=['doctor','appointment_date'],name='unique_appointment_per_doctor'),
    ]