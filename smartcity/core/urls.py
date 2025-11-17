from django.urls import path
from . import views

urlpatterns = [
    # API endpoint for getting the list of cities
    path('api/cities/', views.city_list_api, name='city-list-api'),
]

