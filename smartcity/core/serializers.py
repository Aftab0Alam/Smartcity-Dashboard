from rest_framework import serializers
from .models import City

class CitySerializer(serializers.ModelSerializer):
    class Meta:
        model = City
        # Hum name (display ke liye), slug (API call ke liye),
        # aur coordinates (map pan ke liye) bhejenge
        fields = ['name', 'slug', 'latitude', 'longitude']

