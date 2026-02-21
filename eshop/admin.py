from django.contrib import admin
from django.urls import reverse

from eshop.models import Supplier, Product


@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = ("id", "name", "model", "launch_date")
    list_filter = ("name",)
    search_fields = ("name", "model",)


# @admin.register(Contact)
# class ContactAdmin(admin.ModelAdmin):
#     list_display = ("id", "email", "country", "city", "street", "house")
#     list_filter = ("country", "city")
#     search_fields = ("email", "country", "city", "street")


@admin.register(Supplier)
class SupplierAdmin(admin.ModelAdmin):
    list_display = ("id", "name", "country", "city", "supplier_link", "debt", "level")
    list_filter = ("city", "level",)
    search_fields = ("name", "supplier", "level",)
    actions = ['clear_debt']

    def supplier_link(self, obj):
        if obj.supplier:
            url = reverse('admin:eshop_supplier_change', args=[obj.supplier.id])

            from django.utils.html import format_html
            return format_html(
                '<a href="{}">{}</a>',
                url,
                f'{obj.supplier.name} ({obj.supplier.country}, {obj.supplier.city})'
            )
        return "-"

    def clear_debt(self, request, queryset):
        updated = queryset.update(debt=0)
        self.message_user(request, f'Задолженность очищена у {updated} объектов')

    clear_debt.short_description = "Обнулить задолженность"
