from rest_framework import serializers
from .models import AirSensor, AQIHistory


class AirSensorSerializer(serializers.ModelSerializer):
    """
    Serializer for AirSensor model.
    Includes sensor information, location, and current AQI value.
    """
    city_name = serializers.CharField(source='city.name', read_only=True, allow_null=True)
    last_updated = serializers.DateTimeField(read_only=True)
    
    class Meta:
        model = AirSensor
        fields = ['sensor_id', 'location_name', 'latitude', 'longitude', 'aqi_value', 'city_name', 'last_updated']


class AQIHistorySerializer(serializers.ModelSerializer):
    """
    Serializer for AQIHistory model.
    Includes historical AQI values with timestamps.
    """
    
    class Meta:
        model = AQIHistory
        fields = ['aqi_value', 'timestamp']