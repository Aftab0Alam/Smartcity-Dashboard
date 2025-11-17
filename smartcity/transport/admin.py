from django.contrib import admin
from .models import Bus  # Apne Bus model ko import karein

# Is model ko admin site par register karein
admin.site.register(Bus)