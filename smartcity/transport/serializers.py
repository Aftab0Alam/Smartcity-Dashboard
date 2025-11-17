from rest_framework import serializers
from .models import Bus


class BusSerializer(serializers.ModelSerializer):
    """
    Serializer for Bus model.
    Includes vehicle information and location data.
    """
    city_name = serializers.CharField(source='city.name', read_only=True, allow_null=True)
    
    class Meta:
        model = Bus
        fields = ['vehicle_id', 'route_name', 'latitude', 'longitude', 'city_name']