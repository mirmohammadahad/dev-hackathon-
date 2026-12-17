import random
from datetime import timedelta

from django.contrib.auth.models import User
from django.core.management.base import BaseCommand
from django.utils import timezone

from apps.accounts.models import Profile
from apps.dashboard.models import HealthMetric
from apps.doctors.models import Doctor
from apps.pharmacy.models import Medicine

DOCTORS = [
    ("Dr. Anisur Rahman", "Cardiologist", "National Heart Foundation Hospital", 1000, 18, 4.8),
    ("Dr. Farhana Akter", "Gynecologist", "Dhaka Medical College Hospital", 800, 12, 4.7),
    ("Dr. Mahmudul Hasan", "Medicine Specialist", "Square Hospital", 700, 10, 4.6),
    ("Dr. Nusrat Jahan", "Pediatrician", "Bangladesh Shishu Hospital", 600, 9, 4.8),
    ("Dr. Tanvir Ahmed", "Orthopedic Surgeon", "Popular Medical College Hospital", 1200, 15, 4.5),
    ("Dr. Sabrina Islam", "Dermatologist", "United Hospital", 900, 8, 4.7),
    ("Dr. Rafiqul Karim", "Neurologist", "Labaid Hospital", 1500, 20, 4.9),
    ("Dr. Shirin Sultana", "ENT Specialist", "Evercare Hospital", 800, 11, 4.6),
    ("Dr. Imran Hossain", "Psychiatrist", "National Institute of Mental Health", 1000, 13, 4.7),
    ("Dr. Maliha Rahman", "Eye Specialist", "Bangladesh Eye Hospital", 700, 7, 4.5),
]

MEDICINES = [
    ("Napa 500", "Paracetamol 500mg", "Pain & Fever", 12, "জ্বর ও ব্যথার জন্য"),
    ("Ace 500", "Paracetamol 500mg", "Pain & Fever", 10, "জ্বর ও ব্যথার জন্য"),
    ("Seclo 20", "Omeprazole 20mg", "Gastric", 42, "গ্যাস্ট্রিক ও অম্বলের জন্য"),
    ("Fexo 120", "Fexofenadine 120mg", "Allergy", 60, "অ্যালার্জি ও সর্দির জন্য"),
    ("Orsaline-N", "Oral Rehydration Salt", "Hydration", 5, "ডায়রিয়ায় পানিশূন্যতা রোধে"),
    ("Ceevit", "Vitamin C 250mg", "Vitamins", 30, "ভিটামিন সি"),
    ("Calbo-D", "Calcium + Vitamin D", "Vitamins", 90, "হাড়ের স্বাস্থ্যের জন্য"),
    ("Antacid Syrup", "Aluminium Hydroxide", "Gastric", 80, "অম্বল ও বুক জ্বালার জন্য"),
    ("Cough Syrup", "Herbal Cough Syrup", "Cold & Cough", 110, "কাশির সিরাপ"),
    ("Digital Thermometer", "Fever thermometer", "Devices", 250, "ডিজিটাল থার্মোমিটার"),
    ("BP Monitor", "Automatic BP machine", "Devices", 2200, "ঘরে রক্তচাপ মাপার যন্ত্র"),
    ("Hand Sanitizer 200ml", "Alcohol based", "Hygiene", 150, "হ্যান্ড স্যানিটাইজার"),
    ("Face Mask (50 pcs)", "3-ply surgical mask", "Hygiene", 200, "সার্জিক্যাল মাস্ক"),
    ("Bandage Roll", "Cotton bandage", "First Aid", 40, "ব্যান্ডেজ"),
]


class Command(BaseCommand):
    help = "Create demo doctors, medicines, demo users and sample health data"

    def handle(self, *args, **opts):
        if not Doctor.objects.exists():
            for name, spec, hosp, fee, exp, rating in DOCTORS:
                Doctor.objects.create(
                    name=name, speciality=spec, hospital=hosp, fee=fee,
                    experience_years=exp, rating=rating,
                    bio=f"{name} is an experienced {spec}.",
                )
        if not Medicine.objects.exists():
            for name, gen, cat, price, desc in MEDICINES:
                Medicine.objects.create(name=name, generic_name=gen, category=cat, price=price, description=desc)

        patient = self._user("demo_patient", "Demo Patient", "patient")
        doc_user = self._user("dr_demo", "Dr. Anisur Rahman", "doctor")
        doc = Doctor.objects.filter(name="Dr. Anisur Rahman").first()
        if doc and doc.user is None:
            doc.user = doc_user
            doc.save()

        if not HealthMetric.objects.filter(user=patient).exists():
            random.seed(7)
            now = timezone.now()
            for i in range(7):
                day = now - timedelta(days=6 - i)
                HealthMetric.objects.create(user=patient, metric="bp", value=118 + random.randint(0, 14), value2=76 + random.randint(0, 10), recorded_at=day)
                HealthMetric.objects.create(user=patient, metric="sugar", value=round(5 + random.random() * 2, 1), recorded_at=day)
                HealthMetric.objects.create(user=patient, metric="weight", value=round(68 - i * 0.2, 1), recorded_at=day)
                HealthMetric.objects.create(user=patient, metric="heart_rate", value=70 + random.randint(0, 10), recorded_at=day)

        self.stdout.write(self.style.SUCCESS("Demo data ready."))

    def _user(self, username, full_name, role):
        user, created = User.objects.get_or_create(
            username=username, defaults={"first_name": full_name, "email": f"{username}@example.com"})
        if created:
            user.set_password("Demo@1234")
            user.save()
        Profile.objects.get_or_create(user=user, defaults={"role": role})
        return user