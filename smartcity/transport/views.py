import logging
from django.shortcuts import render, get_object_or_404
from .models import Bus
from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status
from .serializers import BusSerializer
from core.models import City

logger = logging.getLogger(__name__)


def dashboard(request):
    """
    Render the main Smart City Dashboard page.
    
    Args:
        request: HTTP request object
        
    Returns:
        HttpResponse: Rendered dashboard template
    """
    return render(request, 'transport/dashboard.html')


@api_view(['GET'])
def bus_list_api(request):
    """
    API endpoint to retrieve a list of buses.
    
    Query Parameters:
        city (str, optional): Filter buses by city slug
        
    Returns:
        Response: JSON response containing list of buses
    """
    try:
        city_slug = request.GET.get('city', None)
        
        if city_slug:
            try:
                city = City.objects.get(slug=city_slug)
                buses = Bus.objects.filter(city=city)
                logger.info(f"Retrieved {buses.count()} buses for city: {city.name}")
            except City.DoesNotExist:
                logger.warning(f"City not found: {city_slug}")
                return Response({
                    'success': False,
                    'error': 'City not found',
                    'data': []
                }, status=status.HTTP_404_NOT_FOUND)
        else:
            buses = Bus.objects.all()
            logger.info(f"Retrieved {buses.count()} buses (all cities)")

        serializer = BusSerializer(buses, many=True)
        return Response({
            'success': True,
            'count': len(serializer.data),
            'data': serializer.data
        }, status=status.HTTP_200_OK)
        
    except Exception as e:
        logger.error(f"Error retrieving buses: {str(e)}", exc_info=True)
        return Response({
            'success': False,
            'error': 'Failed to retrieve buses',
            'message': str(e)
        }, status=status.HTTP_500_INTERNAL_SERVER_ERROR)


@api_view(['GET'])
def bus_detail_api(request, vehicle_id):
    """
    API endpoint to retrieve details of a specific bus.
    
    Args:
        request: HTTP request object
        vehicle_id (str): Unique identifier of the bus
        
    Returns:
        Response: JSON response containing bus details
    """
    try:
        bus = get_object_or_404(Bus, vehicle_id=vehicle_id)
        serializer = BusSerializer(bus)
        logger.info(f"Retrieved bus details: {vehicle_id}")
        return Response({
            'success': True,
            'data': serializer.data
        }, status=status.HTTP_200_OK)
    except Exception as e:
        logger.error(f"Error retrieving bus {vehicle_id}: {str(e)}", exc_info=True)
        return Response({
            'success': False,
            'error': 'Bus not found',
            'message': str(e)
        }, status=status.HTTP_404_NOT_FOUND)
