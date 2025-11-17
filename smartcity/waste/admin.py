from django.contrib import admin
from .models import SmartBin  # Apne SmartBin model ko import karein

# Is model ko admin site par register karein
admin.site.register(SmartBin)