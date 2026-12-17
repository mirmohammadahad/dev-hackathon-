from django.contrib import admin
from .models import Medicine, Order, Reminder


@admin.register(Medicine)
class MedicineAdmin(admin.ModelAdmin):
    list_display = ("name", "generic_name", "category", "price", "in_stock")
    search_fields = ("name", "generic_name")


admin.site.register(Order)
admin.site.register(Reminder)