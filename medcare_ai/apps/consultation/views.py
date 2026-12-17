from django.contrib.auth.decorators import login_required
from django.db.models import Q
from django.shortcuts import render

from apps.appointments.models import Appointment


@login_required
def home(request):
    appts = (
        Appointment.objects.filter(Q(patient=request.user) | Q(doctor__user=request.user),
                                   status__in=["pending", "confirmed"])
        .select_related("doctor", "patient")
        .order_by("date", "time")
        .distinct()
    )
    demo_room = f"https://meet.jit.si/MedCareAI-demo-{request.user.id}"
    return render(request, "consultation/home.html", {"appts": appts, "demo_room": demo_room})