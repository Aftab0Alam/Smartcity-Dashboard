from django.urls import path
from . import views

urlpatterns = [
    # HTML Page
    path('', views.dashboard, name='dashboard'),
    
    # API List
    path('api/buses/', views.bus_list_api, name='bus-list-api'),
    
    # NAYA API DETAIL URL
    # <str:vehicle_id> ka matlab hai ki URL ka yeh hissa
    # 'vehicle_id' naam ke variable mein save hoga
    path('api/buses/<str:vehicle_id>/', views.bus_detail_api, name='bus-detail-api'),
]