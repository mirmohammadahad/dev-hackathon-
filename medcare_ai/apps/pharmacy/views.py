from django.contrib.auth.decorators import login_required
from django.db.models import Q
from django.shortcuts import get_object_or_404, redirect, render
from django.views.decorators.http import require_POST

from .forms import ReminderForm
from .models import Medicine, Order, Reminder


def _cart(request):
    return request.session.get("cart", {})


def _cart_count(request):
    return sum(_cart(request).values())


@login_required
def shop(request):
    meds = Medicine.objects.all()
    q = request.GET.get("q", "").strip()
    cat = request.GET.get("category", "").strip()
    if q:
        meds = meds.filter(Q(name__icontains=q) | Q(generic_name__icontains=q))
    if cat:
        meds = meds.filter(category=cat)
    cats = Medicine.objects.values_list("category", flat=True).distinct().order_by("category")
    return render(request, "pharmacy/shop.html", {
        "meds": meds, "cats": cats, "q": q, "cat": cat, "cart_count": _cart_count(request),
    })


@login_required
@require_POST
def add_to_cart(request, pk):
    med = get_object_or_404(Medicine, pk=pk, in_stock=True)
    cart = _cart(request)
    cart[str(med.pk)] = cart.get(str(med.pk), 0) + 1
    request.session["cart"] = cart
    return redirect(request.META.get("HTTP_REFERER") or "pharmacy-shop")


@login_required
@require_POST
def remove_from_cart(request, pk):
    cart = _cart(request)
    cart.pop(str(pk), None)
    request.session["cart"] = cart
    return redirect("pharmacy-cart")


@login_required
def cart_view(request):
    items, total = [], 0
    for pid, qty in _cart(request).items():
        med = Medicine.objects.filter(pk=pid).first()
        if med:
            sub = med.price * qty
            items.append({"med": med, "qty": qty, "subtotal": sub})
            total += sub
    orders = Order.objects.filter(user=request.user)[:5]
    return render(request, "pharmacy/cart.html", {
        "items": items, "total": total, "orders": orders, "cart_count": _cart_count(request),
    })


@login_required
@require_POST
def checkout(request):
    lines, total = [], 0
    for pid, qty in _cart(request).items():
        med = Medicine.objects.filter(pk=pid).first()
        if med:
            sub = med.price * qty
            lines.append(f"{med.name} x{qty} = {sub}")
            total += sub
    if lines:
        Order.objects.create(
            user=request.user, items="\n".join(lines), total=total,
            address=request.POST.get("address", "").strip() or "Not provided",
        )
        request.session["cart"] = {}
    return redirect("pharmacy-cart")


@login_required
def reminders(request):
    form = ReminderForm(request.POST or None)
    if request.method == "POST" and form.is_valid():
        r = form.save(commit=False)
        r.user = request.user
        r.save()
        return redirect("pharmacy-reminders")
    items = Reminder.objects.filter(user=request.user)
    data = [{"name": r.medicine_name, "dose": r.dose, "time": r.time.strftime("%H:%M")} for r in items]
    return render(request, "pharmacy/reminders.html", {"form": form, "items": items, "reminder_data": data})


@login_required
@require_POST
def reminder_delete(request, pk):
    get_object_or_404(Reminder, pk=pk, user=request.user).delete()
    return redirect("pharmacy-reminders")