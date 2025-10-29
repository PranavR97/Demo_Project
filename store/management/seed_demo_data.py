from django.core.management.base import BaseCommand
from apps.store.models import Product, Order
import random

class Command(BaseCommand):
    help = "Seed demo products and orders"

    def handle(self, *args, **options):
        Product.objects.all().delete()
        Order.objects.all().delete()

        products = [
            {"name": "Widget A", "sku": "WIDGET-A", "price": 10.00},
            {"name": "Widget B", "sku": "WIDGET-B", "price": 15.50},
            {"name": "Gadget X", "sku": "GADGET-X", "price": 23.00},
            {"name": "Gadget Y", "sku": "GADGET-Y", "price": 8.75},
        ]
        created = []
        for p in products:
            prod = Product.objects.create(name=p["name"], sku=p["sku"], price=p["price"])
            created.append(prod)
        # create random orders
        for _ in range(50):
            prod = random.choice(created)
            qty = random.randint(1, 5)
            Order.objects.create(product=prod, quantity=qty)
        self.stdout.write(self.style.SUCCESS("Seeded demo data"))
