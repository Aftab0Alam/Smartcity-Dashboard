import logging
from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status
from .models import City
from .serializers import CitySerializer

logger = logging.getLogger(__name__)


@api_view(['GET'])
def city_list_api(request):
    """
    API endpoint to retrieve a list of all cities in the system.
    
    Returns:
        Response: JSON response containing list of cities with their details
    """
    try:
        all_cities = City.objects.all().order_by('name')
        serializer = CitySerializer(all_cities, many=True)
        logger.info(f"Retrieved {len(serializer.data)} cities")
        return Response({
            'success': True,
            'count': len(serializer.data),
            'data': serializer.data
        }, status=status.HTTP_200_OK)
    except Exception as e:
        logger.error(f"Error retrieving cities: {str(e)}", exc_info=True)
        return Response({
            'success': False,
            'error': 'Failed to retrieve cities',
            'message': str(e)
        }, status=status.HTTP_500_INTERNAL_SERVER_ERROR)

