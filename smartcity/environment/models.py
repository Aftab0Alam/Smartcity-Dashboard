from django.db import models
from core.models import City  # <-- Ise import karein

class AirSensor(models.Model):
    # ... (aapka purana code jaisa hai waisa hi rakhein)
    sensor_id = models.CharField(max_length=50, unique=True)
    location_name = models.CharField(max_length=200)
    latitude = models.FloatField(default=0.0)
    longitude = models.FloatField(default=0.0)
    aqi_value = models.IntegerField(default=0) 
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

# --- YEH NAYA MODEL ADD KAREIN --- (Ismein koi badlaav nahi)
class AQIHistory(models.Model):
    # Yeh batayega ki yeh history kis sensor ki hai
    sensor = models.ForeignKey(AirSensor, on_delete=models.CASCADE)

    # Us samay ki AQI value
    aqi_value = models.IntegerField()

    # Data kab store hua
    timestamp = models.DateTimeField(auto_now_add=True) 

    def __str__(self):
        return f"{self.sensor.location_name} at {self.timestamp.strftime('%Y-%m-%d %H:%M')}"

