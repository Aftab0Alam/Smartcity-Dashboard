from django.urls import path
from . import views

urlpatterns = [
    # API List
    path('api/bins/', views.smartbin_list_api, name='smartbin-list-api'),
    
    # NAYA API DETAIL URL
    path('api/bins/<str:bin_id>/', views.smartbin_detail_api, name='smartbin-detail-api'),
]