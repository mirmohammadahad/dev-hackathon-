from django.contrib.auth.decorators import login_required
from django.shortcuts import get_object_or_404, redirect, render
from django.utils import timezone
from django.views.decorators.http import require_POST

from apps.appointments.models import Appointment
from .models import HealthMetric

FEATURES = [
    {"icon": "🤖", "title": "AI Health Assistant", "desc": "Ask health questions, get instant guidance", "url": "/assistant/"},
    {"icon": "📅", "title": "Book Appointment", "desc": "Book and manage doctor appointments", "url": "/appointments/"},
    {"icon": "🔍", "title": "Find Doctors", "desc": "Search by speciality and hospital", "url": "/doctors/"},
    {"icon": "🚨", "title": "Smart Emergency SOS", "desc": "One-tap emergency alert with location", "url": "/sos/"},
    {"icon": "🗂️", "title": "Digital Health Records", "desc": "All your reports in one safe place", "url": "/records/"},
    {"icon": "🧾", "title": "AI Report Explainer", "desc": "Understand your medical reports simply", "url": "/report-explainer/"},
    {"icon": "🎥", "title": "Video Consultation", "desc": "Talk to a doctor online", "url": "/consultation/"},
    {"icon": "💊", "title": "Medicine & Pharmacy", "desc": "Order medicines, set reminders", "url": "/pharmacy/"},
    {"icon": "🏥", "title": "Nearby Healthcare", "desc": "Hospitals and pharmacies near you", "url": "/nearby/"},
    {"icon": "📊", "title": "Health Tracker", "desc": "Track BP, sugar, weight and heart rate", "url": "/tracker/"},
]

UNITS = {"bp": "mmHg", "sugar": "mmol/L", "weight": "kg", "heart_rate": "bpm"}


def home(request):
    return render(request, "home.html", {"features": FEATURES})


@login_required
def index(request):
    role = getattr(getattr(request.user, "profile", None), "role", "patient")
    upcoming = Appointment.objects.filter(
        patient=request.user, status__in=["pending", "confirmed"], date__gte=timezone.localdate()
    ).select_related("doctor").order_by("date", "time")[:3]
    return render(request, "dashboard/index.html", {"features": FEATURES, "role": role, "upcoming": upcoming})


@login_required
def tracker(request):
    keys = [k for k, _ in HealthMetric.METRIC_CHOICES]
    if request.method == "POST":
        metric = request.POST.get("metric")
        try:
            value = float(request.POST.get("value"))
            v2 = request.POST.get("value2")
            value2 = float(v2) if v2 else None
        except (TypeError, ValueError):
            value = None
        if metric in keys and value is not None:
            HealthMetric.objects.create(
                user=request.user, metric=metric, value=value,
                value2=value2 if metric == "bp" else None,
                note=request.POST.get("note", "").strip()[:150],
            )
        return redirect("tracker")

    chart_data, cards = {}, []
    for key, label in HealthMetric.METRIC_CHOICES:
        qs = list(HealthMetric.objects.filter(user=request.user, metric=key).order_by("-recorded_at")[:20])[::-1]
        chart_data[key] = {
            "label": label,
            "labels": [timezone.localtime(m.recorded_at).strftime("%d %b") for m in qs],
            "values": [m.value for m in qs],
            "values2": [m.value2 for m in qs],
        }
        cards.append({"key": key, "label": label, "unit": UNITS[key], "latest": qs[-1] if qs else None})

    entries = HealthMetric.objects.filter(user=request.user)[:10]
    return render(request, "dashboard/tracker.html", {
        "cards": cards, "chart_data": chart_data, "entries": entries,
        "choices": HealthMetric.METRIC_CHOICES, "units": UNITS,
    })


@login_required
@require_POST
def tracker_delete(request, pk):
    get_object_or_404(HealthMetric, pk=pk, user=request.user).delete()
    return redirect("tracker")