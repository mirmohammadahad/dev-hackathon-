from django.contrib.auth.decorators import login_required
from django.http import HttpResponseForbidden
from django.shortcuts import get_object_or_404, redirect, render
from django.views.decorators.http import require_POST

from apps.doctors.models import Doctor
from .forms import AppointmentForm
from .models import Appointment


@login_required
def book(request, doctor_id):
    doctor = get_object_or_404(Doctor, pk=doctor_id)
    form = AppointmentForm(request.POST or None)
    if request.method == "POST" and form.is_valid():
        appt = form.save(commit=False)
        appt.patient = request.user
        appt.doctor = doctor
        appt.save()
        return redirect("appointment-list")
    return render(request, "appointments/book.html", {"form": form, "doctor": doctor})


@login_required
def appointment_list(request):
    mine = Appointment.objects.filter(patient=request.user).select_related("doctor")
    incoming = Appointment.objects.filter(doctor__user=request.user).select_related("patient", "doctor")
    return render(request, "appointments/list.html", {"mine": mine, "incoming": incoming})


@login_required
@require_POST
def update_status(request, pk, action):
    appt = get_object_or_404(Appointment, pk=pk)
    is_doctor = appt.doctor.user_id == request.user.id
    is_patient = appt.patient_id == request.user.id
    if action == "cancel" and (is_doctor or is_patient):
        appt.status = "cancelled"
    elif action == "confirm" and is_doctor:
        appt.status = "confirmed"
    elif action == "complete" and is_doctor:
        appt.status = "completed"
    else:
        return HttpResponseForbidden("Not allowed")
    appt.save()
    return redirect("appointment-list")