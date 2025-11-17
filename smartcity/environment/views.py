import logging
import requests
import datetime
from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status
from django.conf import settings
from django.utils import timezone
from .models import AirSensor, AQIHistory
from .serializers import AirSensorSerializer, AQIHistorySerializer
from core.models import City

logger = logging.getLogger(__name__)


def map_aqi_value(aqi_index):
    """
    Map OpenWeatherMap AQI index (1-5) to approximate AQI value.
    
    Args:
        aqi_index (int): AQI index from OpenWeatherMap API (1-5)
        
    Returns:
        int: Approximate AQI value
    """
    mapping = {1: 40, 2: 80, 3: 150, 4: 250, 5: 350}
    return mapping.get(aqi_index, 0)


@api_view(['GET'])
def airsensor_list_api(request):
    """
    API endpoint to retrieve a list of air quality sensors with real-time AQI data.
    Fetches current AQI from OpenWeatherMap API for each sensor.
    
    Query Parameters:
        city (str, optional): Filter sensors by city slug
        
    Returns:
        Response: JSON response containing list of sensors with updated AQI values
    """
    try:
        city_slug = request.GET.get('city', None)
        
        # Filter sensors by city if provided
        if city_slug:
            try:
                city = City.objects.get(slug=city_slug)
                all_sensors = AirSensor.objects.filter(city=city)
                logger.info(f"Retrieving sensors for city: {city.name}")
            except City.DoesNotExist:
                logger.warning(f"City not found: {city_slug}")
                return Response({
                    'success': False,
                    'error': 'City not found',
                    'data': []
                }, status=status.HTTP_404_NOT_FOUND)
        else:
            all_sensors = AirSensor.objects.all()
        
        api_key = settings.OPENWEATHER_API_KEY
        updated_sensor_data = []
        update_count = 0

        for sensor in all_sensors:
            url = f"http://api.openweathermap.org/data/2.5/air_pollution?lat={sensor.latitude}&lon={sensor.longitude}&appid={api_key}"
            
            try:
                response = requests.get(url, timeout=5)
                
                if response.status_code == 200:
                    data = response.json()
                    
                    if 'list' in data and len(data['list']) > 0:
                        real_aqi_index = data['list'][0]['main']['aqi']
                        sensor.aqi_value = map_aqi_value(real_aqi_index)
                        
                        # Save to database
                        sensor.save()
                        
                        # Create history entry
                        AQIHistory.objects.create(
                            sensor=sensor,
                            aqi_value=sensor.aqi_value
                        )
                        
                        update_count += 1
                        logger.debug(f"Updated AQI for sensor {sensor.sensor_id}: {sensor.aqi_value}")
                    else:
                        logger.warning(f"API response missing 'list' key for sensor {sensor.sensor_id}")
                else:
                    logger.warning(f"API call failed for sensor {sensor.sensor_id}. Status: {response.status_code}")
                    
            except requests.exceptions.Timeout:
                logger.error(f"Timeout fetching AQI data for sensor {sensor.sensor_id}")
            except requests.exceptions.RequestException as e:
                logger.error(f"Request exception for sensor {sensor.sensor_id}: {str(e)}")
            except Exception as e:
                logger.error(f"Exception during API call for {sensor.sensor_id}: {str(e)}", exc_info=True)
            
            updated_sensor_data.append(sensor)

        serializer = AirSensorSerializer(updated_sensor_data, many=True)
        logger.info(f"Retrieved {len(serializer.data)} sensors, updated {update_count} AQI values")
        
        return Response({
            'success': True,
            'count': len(serializer.data),
            'updated': update_count,
            'data': serializer.data
        }, status=status.HTTP_200_OK)
        
    except Exception as e:
        logger.error(f"Error retrieving sensors: {str(e)}", exc_info=True)
        return Response({
            'success': False,
            'error': 'Failed to retrieve sensors',
            'message': str(e)
        }, status=status.HTTP_500_INTERNAL_SERVER_ERROR)


@api_view(['GET'])
def airsensor_detail_api(request, sensor_id):
    """
    API endpoint to retrieve details of a specific air quality sensor.
    
    Args:
        request: HTTP request object
        sensor_id (str): Unique identifier of the sensor
        
    Returns:
        Response: JSON response containing sensor details
    """
    try:
        sensor = AirSensor.objects.get(sensor_id=sensor_id)
        serializer = AirSensorSerializer(sensor)
        logger.info(f"Retrieved sensor details: {sensor_id}")
        return Response({
            'success': True,
            'data': serializer.data
        }, status=status.HTTP_200_OK)
    except AirSensor.DoesNotExist:
        logger.warning(f"Sensor not found: {sensor_id}")
        return Response({
            'success': False,
            'error': 'Sensor not found'
        }, status=status.HTTP_404_NOT_FOUND)
    except Exception as e:
        logger.error(f"Error retrieving sensor {sensor_id}: {str(e)}", exc_info=True)
        return Response({
            'success': False,
            'error': 'Failed to retrieve sensor',
            'message': str(e)
        }, status=status.HTTP_500_INTERNAL_SERVER_ERROR)


@api_view(['GET'])
def airsensor_history_api(request, sensor_id):
    """
    API endpoint to retrieve AQI history for a specific sensor (last 5 days).
    
    Args:
        request: HTTP request object
        sensor_id (str): Unique identifier of the sensor
        
    Returns:
        Response: JSON response containing AQI history data
    """
    try:
        sensor = AirSensor.objects.get(sensor_id=sensor_id)
    except AirSensor.DoesNotExist:
        logger.warning(f"Sensor not found for history: {sensor_id}")
        return Response({
            'success': False,
            'error': 'Sensor not found'
        }, status=status.HTTP_404_NOT_FOUND)

    try:
        five_days_ago = timezone.now() - datetime.timedelta(days=5)
        
        history_data = AQIHistory.objects.filter(
            sensor=sensor,
            timestamp__gte=five_days_ago
        ).order_by('timestamp')
        
        serializer = AQIHistorySerializer(history_data, many=True)
        logger.info(f"Retrieved {len(serializer.data)} history records for sensor {sensor_id}")
        
        return Response({
            'success': True,
            'count': len(serializer.data),
            'data': serializer.data
        }, status=status.HTTP_200_OK)
        
    except Exception as e:
        logger.error(f"Error retrieving history for sensor {sensor_id}: {str(e)}", exc_info=True)
        return Response({
            'success': False,
            'error': 'Failed to retrieve history',
            'message': str(e)
        }, status=status.HTTP_500_INTERNAL_SERVER_ERROR)
