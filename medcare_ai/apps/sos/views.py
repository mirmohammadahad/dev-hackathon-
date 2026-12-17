import json
import re
from urllib.parse import quote

from django.contrib.auth.decorators import login_required
from django.http import JsonResponse
from django.shortcuts import get_object_or_404, redirect, render
from django.views.decorators.http import require_POST

from ai_engine.client import ask_claude
from .models import SOSAlert, SOSContact

EMERGENCY_TYPES = [
    "Heart attack / chest pain", "Stroke", "Severe bleeding", "Choking", "Burn",
    "Accident / injury", "Breathing problem", "Unconscious person", "Snake bite", "Other emergency",
]


def _wa_number(phone):
    digits = re.sub(r"\D", "", phone)
    if digits.startswith("0"):
        digits = "88" + digits
    return digits


@login_required
def sos_home(request):
    return render(request, "sos/home.html", {
        "contacts": SOSContact.objects.filter(user=request.user),
        "types": EMERGENCY_TYPES,
        "alerts": SOSAlert.objects.filter(user=request.user)[:5],
    })


@login_required
@require_POST
def add_contact(request):
    name = request.POST.get("name", "").strip()
    phone = request.POST.get("phone", "").strip()
    relation = request.POST.get("relation", "").strip()
    if name and phone:
        SOSContact.objects.create(user=request.user, name=name, phone=phone, relation=relation)
    return redirect("sos-home")


@login_required
@require_POST
def delete_contact(request, pk):
    get_object_or_404(SOSContact, pk=pk, user=request.user).delete()
    return redirect("sos-home")


@login_required
@require_POST
def api_alert(request):
    try:
        data = json.loads(request.body or "{}")
    except ValueError:
        data = {}
    etype = (data.get("type") or "Other emergency")[:100]
    try:
        lat = float(data.get("lat"))
        lng = float(data.get("lng"))
    except (TypeError, ValueError):
        lat = lng = None

    SOSAlert.objects.create(user=request.user, emergency_type=etype, latitude=lat, longitude=lng)

    name = request.user.first_name or request.user.username
    map_link = f"https://www.google.com/maps?q={lat},{lng}" if lat is not None else ""
    text = f"EMERGENCY! {name} needs help ({etype})."
    if map_link:
        text += f" Location: {map_link}"

    contacts = [{
        "name": c.name,
        "phone": c.phone,
        "sms": f"sms:{c.phone}?body={quote(text)}",
        "whatsapp": f"https://wa.me/{_wa_number(c.phone)}?text={quote(text)}",
    } for c in SOSContact.objects.filter(user=request.user)]

    try:
        guide = ask_claude(
            [{"role": "user", "content": f"Emergency type: {etype}. Give immediate first-aid steps."}],
            "first_aid", max_tokens=600,
        )
    except Exception:
        guide = "এখনই 999 এ কল করুন অথবা নিকটস্থ হাসপাতালে যান। রোগীকে একা রাখবেন না।"

    return JsonResponse({"map_link": map_link, "message": text, "contacts": contacts, "guide": guide})