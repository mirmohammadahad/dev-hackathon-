from django.contrib.auth.decorators import login_required
from django.shortcuts import get_object_or_404, redirect, render
from django.views.decorators.http import require_POST

from .forms import RecordForm
from .models import HealthRecord


@login_required
def record_list(request):
    form = RecordForm(request.POST or None, request.FILES or None)
    if request.method == "POST" and form.is_valid():
        rec = form.save(commit=False)
        rec.user = request.user
        rec.save()
        return redirect("record-list")
    records = HealthRecord.objects.filter(user=request.user)
    return render(request, "records/list.html", {"form": form, "records": records})


@login_required
@require_POST
def record_delete(request, pk):
    rec = get_object_or_404(HealthRecord, pk=pk, user=request.user)
    rec.file.delete(save=False)
    rec.delete()
    return redirect("record-list")