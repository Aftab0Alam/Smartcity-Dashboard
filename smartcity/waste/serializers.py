from rest_framework import serializers
from .models import SmartBin


class SmartBinSerializer(serializers.ModelSerializer):
    """
    Serializer for SmartBin model.
    Includes bin information, location, and fill level data.
    """
    city_name = serializers.CharField(source='city.name', read_only=True, allow_null=True)
    last_updated = serializers.DateTimeField(read_only=True)
    
    class Meta:
        model = SmartBin
        fields = ['bin_id', 'location_name', 'latitude', 'longitude', 'fill_level', 'city_name', 'last_updated']