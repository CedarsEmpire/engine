from django.db import models

class Zone(models.Model):
    name = models.CharField(max_length=50, unique=True)
    code = models.CharField(max_length=2, unique=True)
    is_active = models.BooleanField(default=True, help_text="Master ON/OFF switch for the whole region")

    def __str__(self):
        return f"{self.name} - {'ON' if self.is_active else 'OFF'}"

class Country(models.Model):
    name = models.CharField(max_length=100, unique=True)
    code = models.CharField(max_length=2, unique=True)
    zone = models.ForeignKey(Zone, on_delete=models.CASCADE, related_name='countries')
    is_active = models.BooleanField(default=True, help_text="ON/OFF switch for this one country")

    @property
    def is_operational(self):
        # Works ONLY if BOTH Zone AND Country are ON
        return self.is_active and self.zone.is_active

    def __str__(self):
        return f"{self.name} ({self.zone.code})"
