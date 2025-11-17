from django.contrib import admin
from .models import AirSensor  # Apne AirSensor model ko import karein

# Is model ko admin site par register karein
admin.site.register(AirSensor)