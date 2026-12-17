from django.db.models import Q
from django.shortcuts import render

from .models import Doctor


def doctor_list(request):
    doctors = Doctor.objects.all()
    q = request.GET.get("q", "").strip()
    spec = request.GET.get("speciality", "").strip()
    if q:
        doctors = doctors.filter(Q(name__icontains=q) | Q(hospital__icontains=q) | Q(speciality__icontains=q))
    if spec:
        doctors = doctors.filter(speciality=spec)
    specialities = Doctor.objects.values_list("speciality", flat=True).distinct().order_by("speciality")
    return render(request, "doctors/list.html", {
        "doctors": doctors, "specialities": specialities, "q": q, "spec": spec,
    })