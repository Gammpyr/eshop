from django.core.management.base import BaseCommand

from eshop.models import Supplier


class Command(BaseCommand):
    help = "Add suppliers"

    def handle(self, *args, **kwargs):
        supplier_list = [
            {"name": "Завод", "country": "Россия", "city": "Москва"},
            {"name": "Розничная сеть", "country": "Россия", "city": "Астрахань", "supplier": 1},
            {"name": "Индивидуальный предприниматель", "country": "Россия", "city": "Астрахань", "supplier": 2},
        ]

        for supplier in supplier_list:
            if not supplier.get("supplier"):
                Supplier.objects.create(name=supplier["name"], country=supplier["country"], city=supplier["city"])
                # supplier_id = Supplier.objects.get(name=supplier['name']).id
            else:
                Supplier.objects.create(
                    name=supplier["name"],
                    country=supplier["country"],
                    city=supplier["city"],
                    supplier=Supplier.objects.get(id=supplier["supplier"]),
                )
            self.stdout.write(self.style.SUCCESS(f"Добавлен поставщик: {supplier['name']}"))
