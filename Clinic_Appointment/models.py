from django.db import models

# Create your models here.


class Doctor(models.Model):
    name = models.CharField(max_length=128)
    specialization = models.CharField(max_length=128)
    available_from = models.TimeField()
    available_to = models.TimeField()
    is_available = models.BooleanField(default=True)

    def __str__(self):
        return f"Dr.{self.name}"


class Patient(models.Model):
    name = models.CharField(max_length=128)
    email = models.EmailField()
    phone = models.CharField(max_length=11)

    def __str__(self):
        return self.name


class Appointment(models.Model):
    doctor = models.ForeignKey(Doctor, on_delete=models.CASCADE)
    patient = models.ForeignKey(Patient, on_delete=models.CASCADE)
    date = models.DateField()
    time = models.TimeField()
