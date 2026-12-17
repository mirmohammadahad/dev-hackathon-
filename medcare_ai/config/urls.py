from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path("admin/", admin.site.urls),
    path("accounts/", include("apps.accounts.urls")),
    path("assistant/", include("apps.assistant.urls")),
    path("doctors/", include("apps.doctors.urls")),
    path("appointments/", include("apps.appointments.urls")),
    path("consultation/", include("apps.consultation.urls")),
    path("records/", include("apps.records.urls")),
    path("report-explainer/", include("apps.report_explainer.urls")),
    path("sos/", include("apps.sos.urls")),
    path("pharmacy/", include("apps.pharmacy.urls")),
    path("nearby/", include("apps.nearby.urls")),
    path("", include("apps.dashboard.urls")),
] + static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)