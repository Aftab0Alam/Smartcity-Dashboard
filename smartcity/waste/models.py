from django.db import models
from core.models import City  # City model ko import karein

class SmartBin(models.Model):
    bin_id = models.CharField(max_length=50, unique=True)
    location_name = models.CharField(max_length=200)
    latitude = models.FloatField(default=0.0)
    longitude = models.FloatField(default=0.0)
    fill_level = models.IntegerField(default=0) 
    last_updated = models.DateTimeField(auto_now=True)
    
    # --- YEH NAYA FIELD ADD KAREIN ---
    # null=True aur blank=True hum isliye add kar rahe hain taaki
    # puraane data ko migrate karne mein error na aaye.
    city = models.ForeignKey(City, on_delete=models.CASCADE, null=True, blank=True)
    
    def __str__(self):
        # Admin panel mein naam ko behtar dikhane ke liye update kiya
        if self.city:
            return f"{self.location_name} ({self.city.name})"
        else:
            return f"{self.location_name} (No City)"

