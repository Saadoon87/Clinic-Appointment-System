from django.urls import path
from .views import *

urlpatterns = [
    path('Doctors/', DoctorsAPIView.as_view(), name='Doctors'),
    path('Patients/', PatientAPIView.as_view(), name='Patients'),
    path('Appointments/', AppointmentAPIView.as_view(), name='Appointments'),
    path('Appointments/Delete/<int:pk>/', AppointmentAPIView.as_view(),
         name='DeleteAppointment'),
]
