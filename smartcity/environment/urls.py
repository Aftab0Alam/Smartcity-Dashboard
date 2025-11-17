from django.urls import path
from . import views

urlpatterns = [
    # List API
    path('api/sensors/', views.airsensor_list_api, name='airsensor-list-api'),

    # Detail API
    path('api/sensors/<str:sensor_id>/', views.airsensor_detail_api, name='airsensor-detail-api'),
    path('api/sensors/<str:sensor_id>/history/', views.airsensor_history_api, name='airsensor-history-api'),
]