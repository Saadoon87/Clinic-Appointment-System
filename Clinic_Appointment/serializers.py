from rest_framework import serializers
from .models import *


class DoctorSerializer(serializers.ModelSerializer):
    class Meta:
        model = Doctor
        fields = '__all__'


class PatientSerializer(serializers.ModelSerializer):
    class Meta:
        model = Patient
        fields = '__all__'


class AppointmentSerializer(serializers.ModelSerializer):
    doctor = serializers.SlugRelatedField(
        queryset=Doctor.objects.all(),
        slug_field='name'
    )
    patient = serializers.SlugRelatedField(
        queryset=Patient.objects.all(),
        slug_field='name'
    )
    Doctor_specialization = serializers.CharField(
        source='doctor.specialization', read_only=True)

    class Meta:
        model = Appointment
        fields = '__all__'
