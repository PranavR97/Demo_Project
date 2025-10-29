from django.core.management.base import BaseCommand
import requests
from apps.store.models import ExchangeRate
from decimal import Decimal

class Command(BaseCommand):
    help = "Fetch latest exchange rate (example: USD -> INR) from exchangerate.host"

    def handle(self, *args, **options):
        base = "USD"
        target = "INR"
        url = f"https://api.exchangerate.host/latest?base={base}&symbols={target}"
        resp = requests.get(url, timeout=10)
        resp.raise_for_status()
        data = resp.json()
        rate = data["rates"].get(target)
        if rate:
            ExchangeRate.objects.create(base_currency=base, target_currency=target, rate=Decimal(str(rate)))
            self.stdout.write(self.style.SUCCESS(f"Saved rate {base}->{target} = {rate}"))
        else:
            self.stdout.write(self.style.ERROR("Rate not found"))
