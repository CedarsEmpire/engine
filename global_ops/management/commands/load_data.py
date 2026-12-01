from django.core.management.base import BaseCommand
from global_ops.models import Zone, Country
from global_ops.data import ZONES, COUNTRIES

class Command(BaseCommand):
    help = 'Load 5 zones and 197 countries into the database'

    def handle(self, *args, **options):
        # 1. Load Zones
        for code, name in ZONES:
            zone, created = Zone.objects.get_or_create(
                code=code,
                defaults={'name': name, 'is_active': True}
            )
            if created:
                self.stdout.write(f"Created Zone: {name}")
            else:
                self.stdout.write(f"Zone already exists: {name}")

        # 2. Load Countries
        count = 0
        for code, name, zone_code in COUNTRIES:
            zone = Zone.objects.get(code=zone_code)
            country, created = Country.objects.get_or_create(
                code=code,
                defaults={'name': name, 'zone': zone, 'is_active': True}
            )
            if created:
                count += 1

        self.stdout.write(self.style.SUCCESS(f'DONE: {count} new countries loaded, 197 total should exist'))
