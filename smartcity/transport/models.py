from django.db import models
from core.models import City # City model ko import karein

class Bus(models.Model):
    vehicle_id = models.CharField(max_length=50)
    route_name = models.CharField(max_length=100)
    latitude = models.FloatField(default=0.0)  # GPS location
    longitude = models.FloatField(default=0.0) # GPS location

    # --- YEH NAYA FIELD ADD KAREIN ---
    # null=True aur blank=True hum isliye add kar rahe hain taaki
    # puraane data ko migrate karne mein error na aaye.
    city = models.ForeignKey(City, on_delete=models.CASCADE, null=True, blank=True)

    def __str__(self):
        # Admin panel mein naam ko behtar dikhane ke liye update kiya
        if self.city:
            return f"{self.vehicle_id} ({self.city.name})"
        else:
            return f"{self.vehicle_id} (No City)"

