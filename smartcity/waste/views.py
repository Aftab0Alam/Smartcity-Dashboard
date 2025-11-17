import logging
from django.shortcuts import get_object_or_404
from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status
from .models import SmartBin
from .serializers import SmartBinSerializer
from core.models import City

logger = logging.getLogger(__name__)


@api_view(['GET'])
def smartbin_list_api(request):
    """
    API endpoint to retrieve a list of smart bins with fill level >= 80%.
    
    Query Parameters:
        city (str, optional): Filter bins by city slug
        
    Returns:
        Response: JSON response containing list of full bins
    """
    try:
        city_slug = request.GET.get('city', None)
        base_query = SmartBin.objects.filter(fill_level__gte=80)

        if city_slug:
            try:
                city = City.objects.get(slug=city_slug)
                full_bins = base_query.filter(city=city)
                logger.info(f"Retrieved {full_bins.count()} full bins for city: {city.name}")
            except City.DoesNotExist:
                logger.warning(f"City not found: {city_slug}")
                return Response({
                    'success': False,
                    'error': 'City not found',
                    'data': []
                }, status=status.HTTP_404_NOT_FOUND)
        else:
            full_bins = base_query.all()
            logger.info(f"Retrieved {full_bins.count()} full bins (all cities)")

        serializer = SmartBinSerializer(full_bins, many=True)
        return Response({
            'success': True,
            'count': len(serializer.data),
            'data': serializer.data
        }, status=status.HTTP_200_OK)
        
    except Exception as e:
        logger.error(f"Error retrieving bins: {str(e)}", exc_info=True)
        return Response({
            'success': False,
            'error': 'Failed to retrieve bins',
            'message': str(e)
        }, status=status.HTTP_500_INTERNAL_SERVER_ERROR)


@api_view(['GET'])
def smartbin_detail_api(request, bin_id):
    """
    API endpoint to retrieve details of a specific smart bin.
    
    Args:
        request: HTTP request object
        bin_id (str): Unique identifier of the bin
        
    Returns:
        Response: JSON response containing bin details
    """
    try:
        bin = get_object_or_404(SmartBin, bin_id=bin_id)
        serializer = SmartBinSerializer(bin)
        logger.info(f"Retrieved bin details: {bin_id}")
        return Response({
            'success': True,
            'data': serializer.data
        }, status=status.HTTP_200_OK)
    except Exception as e:
        logger.error(f"Error retrieving bin {bin_id}: {str(e)}", exc_info=True)
        return Response({
            'success': False,
            'error': 'Bin not found',
            'message': str(e)
        }, status=status.HTTP_404_NOT_FOUND)
