import requests
from django.conf import settings
from django.core.management.base import BaseCommand
from environment.models import AirSensor, AQIHistory

# Yeh helper function humne views.py se copy kiya hai
def map_aqi_value(aqi_index):
    mapping = {1: 40, 2: 80, 3: 150, 4: 250, 5: 350} # 1=Good, 5=Severe
    return mapping.get(aqi_index, 0)

class Command(BaseCommand):
    help = 'Fetches live AQI data from OpenWeatherMap and saves it to the AQIHistory model'

    def handle(self, *args, **kwargs):
        self.stdout.write("Starting AQI history fetch...")
        
        api_key = settings.OPENWEATHER_API_KEY
        sensors = AirSensor.objects.all()
        count = 0

        for sensor in sensors:
            url = f"http://api.openweathermap.org/data/2.5/air_pollution?lat={sensor.latitude}&lon={sensor.longitude}&appid={api_key}"
            
            try:
                response = requests.get(url)
                data = response.json()

                if response.status_code == 200 and 'list' in data:
                    real_aqi_index = data['list'][0]['main']['aqi']
                    mapped_aqi_value = map_aqi_value(real_aqi_index)
                    
                    # Naya History record banayein aur save karein
                    AQIHistory.objects.create(
                        sensor=sensor,
                        aqi_value=mapped_aqi_value
                    )
                    count += 1
                else:
                    self.stderr.write(self.style.ERROR(f"API call FAILED for {sensor.sensor_id}. Response: {data}"))

            except Exception as e:
                self.stderr.write(self.style.ERROR(f"Exception for {sensor.sensor_id}: {e}"))
        
        self.stdout.write(self.style.SUCCESS(f"Successfully fetched and saved history for {count} sensors."))