"""
Management command to load sample cities and data for the Smart City Dashboard.
This command creates 10 cities with sample buses, bins, and sensors.
"""
from django.core.management.base import BaseCommand
from core.models import City
from transport.models import Bus
from waste.models import SmartBin
from environment.models import AirSensor
import random


class Command(BaseCommand):
    help = 'Loads 10 cities with sample data (buses, bins, sensors)'

    def handle(self, *args, **options):
        self.stdout.write(self.style.SUCCESS('Starting to load sample data...'))

        # Define 10 major cities with their coordinates
        cities_data = [
            {'name': 'New Delhi', 'slug': 'new-delhi', 'lat': 28.6139, 'lon': 77.2090},
            {'name': 'Mumbai', 'slug': 'mumbai', 'lat': 19.0760, 'lon': 72.8777},
            {'name': 'Bangalore', 'slug': 'bangalore', 'lat': 12.9716, 'lon': 77.5946},
            {'name': 'Kolkata', 'slug': 'kolkata', 'lat': 22.5726, 'lon': 88.3639},
            {'name': 'Chennai', 'slug': 'chennai', 'lat': 13.0827, 'lon': 80.2707},
            {'name': 'Hyderabad', 'slug': 'hyderabad', 'lat': 17.3850, 'lon': 78.4867},
            {'name': 'Pune', 'slug': 'pune', 'lat': 18.5204, 'lon': 73.8567},
            {'name': 'Ahmedabad', 'slug': 'ahmedabad', 'lat': 23.0225, 'lon': 72.5714},
            {'name': 'Jaipur', 'slug': 'jaipur', 'lat': 26.9124, 'lon': 75.7873},
            {'name': 'Surat', 'slug': 'surat', 'lat': 21.1702, 'lon': 72.8311},
        ]

        # Create or get cities
        cities = []
        for city_info in cities_data:
            city, created = City.objects.get_or_create(
                slug=city_info['slug'],
                defaults={
                    'name': city_info['name'],
                    'latitude': city_info['lat'],
                    'longitude': city_info['lon']
                }
            )
            cities.append(city)
            if created:
                self.stdout.write(self.style.SUCCESS(f'Created city: {city.name}'))
            else:
                self.stdout.write(self.style.WARNING(f'City already exists: {city.name}'))

        # Create sample data for each city
        for city in cities:
            # Create 3-5 buses per city
            num_buses = random.randint(3, 5)
            for i in range(num_buses):
                Bus.objects.get_or_create(
                    vehicle_id=f"{city.slug.upper()}-BUS-{i+1:03d}",
                    defaults={
                        'route_name': f"Route {chr(65+i)} - {city.name}",
                        'latitude': city.latitude + random.uniform(-0.05, 0.05),
                        'longitude': city.longitude + random.uniform(-0.05, 0.05),
                        'city': city
                    }
                )

            # Create 5-8 bins per city (some full, some not)
            num_bins = random.randint(5, 8)
            for i in range(num_bins):
                fill_level = random.randint(60, 100)  # Some will be >= 80%
                SmartBin.objects.get_or_create(
                    bin_id=f"{city.slug.upper()}-BIN-{i+1:03d}",
                    defaults={
                        'location_name': f"{city.name} Location {i+1}",
                        'latitude': city.latitude + random.uniform(-0.08, 0.08),
                        'longitude': city.longitude + random.uniform(-0.08, 0.08),
                        'fill_level': fill_level,
                        'city': city
                    }
                )

            # Create 3-4 air quality sensors per city
            num_sensors = random.randint(3, 4)
            for i in range(num_sensors):
                AirSensor.objects.get_or_create(
                    sensor_id=f"{city.slug.upper()}-SENSOR-{i+1:03d}",
                    defaults={
                        'location_name': f"{city.name} Monitoring Station {i+1}",
                        'latitude': city.latitude + random.uniform(-0.06, 0.06),
                        'longitude': city.longitude + random.uniform(-0.06, 0.06),
                        'aqi_value': random.randint(40, 200),  # Random AQI value
                        'city': city
                    }
                )

        self.stdout.write(self.style.SUCCESS(f'\nSuccessfully loaded data for {len(cities)} cities!'))
        self.stdout.write(self.style.SUCCESS(f'Total buses: {Bus.objects.count()}'))
        self.stdout.write(self.style.SUCCESS(f'Total bins: {SmartBin.objects.count()}'))
        self.stdout.write(self.style.SUCCESS(f'Total sensors: {AirSensor.objects.count()}'))

