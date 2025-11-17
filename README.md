# Smart City Dashboard

A comprehensive Django-based Smart City monitoring system that provides real-time tracking of transportation, waste management, and air quality across multiple cities.

## Features

- 🚌 **Transport Monitoring**: Real-time bus tracking and route information
- 🗑️ **Waste Management**: Smart bin monitoring with fill level alerts (≥80%)
- 💨 **Air Quality**: Real-time AQI monitoring with 5-day history charts
- 🗺️ **Interactive Map**: Leaflet-based map with layer controls
- 🏙️ **Multi-City Support**: Filter and view data by city
- 📊 **Data Visualization**: Interactive charts for AQI trends
- 🔄 **Auto-Refresh**: Automatic data updates every 30 seconds

## Technology Stack

- **Backend**: Django 4.1.1
- **API**: Django REST Framework
- **Frontend**: HTML5, CSS3, JavaScript (Vanilla)
- **Maps**: Leaflet.js
- **Charts**: Chart.js
- **Database**: SQLite (default, easily configurable for PostgreSQL/MySQL)
- **External API**: OpenWeatherMap (for air quality data)

## Prerequisites

- Python 3.8 or higher
- pip (Python package manager)
- Virtual environment (recommended)

## Installation

### 1. Clone the Repository

```bash
git clone <repository-url>
cd SmartCityProject/smartcity
```

### 2. Create Virtual Environment

```bash
# Windows
python -m venv venv
venv\Scripts\activate

# Linux/Mac
python3 -m venv venv
source venv/bin/activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Environment Configuration

Create a `.env` file in the `smartcity` directory (copy from `.env.example`):

```bash
# Copy the example file
cp .env.example .env
```

Edit `.env` and add your configuration:

```env
SECRET_KEY=your-secret-key-here
DEBUG=True
ALLOWED_HOSTS=localhost,127.0.0.1
OPENWEATHER_API_KEY=your-openweather-api-key-here
```

**Note**: Get your OpenWeatherMap API key from [OpenWeatherMap](https://openweathermap.org/api)

### 5. Database Setup

```bash
# Run migrations
python manage.py migrate

# Create superuser (optional, for admin access)
python manage.py createsuperuser
```

### 6. Load Sample Data (Optional)

You can add sample data through the Django admin panel or create a management command.

### 7. Run the Development Server

```bash
python manage.py runserver
```

The application will be available at `http://127.0.0.1:8000/`

## Project Structure

```
smartcity/
├── core/              # Core app (City model)
├── transport/         # Bus tracking app
├── waste/             # Smart bin management app
├── environment/       # Air quality monitoring app
├── smartcity/         # Main project settings
│   ├── settings.py    # Django settings
│   ├── urls.py        # Main URL configuration
│   └── ...
├── manage.py          # Django management script
├── requirements.txt   # Python dependencies
├── .env.example       # Environment variables template
└── README.md          # This file
```

## API Endpoints

### Cities
- `GET /api/cities/` - List all cities

### Buses
- `GET /api/buses/` - List all buses
- `GET /api/buses/?city=<city_slug>` - Filter buses by city
- `GET /api/buses/<vehicle_id>/` - Get specific bus details

### Smart Bins
- `GET /api/bins/` - List all full bins (fill_level ≥ 80%)
- `GET /api/bins/?city=<city_slug>` - Filter bins by city
- `GET /api/bins/<bin_id>/` - Get specific bin details

### Air Quality Sensors
- `GET /api/sensors/` - List all sensors with real-time AQI
- `GET /api/sensors/?city=<city_slug>` - Filter sensors by city
- `GET /api/sensors/<sensor_id>/` - Get specific sensor details
- `GET /api/sensors/<sensor_id>/history/` - Get 5-day AQI history

## Usage

### Dashboard

Access the main dashboard at `http://127.0.0.1:8000/`

**Features:**
- Use the city filter dropdown to view data for a specific city
- Click on map markers to view detailed information
- Toggle map layers to show/hide buses, bins, or sensors
- View AQI history charts for air quality sensors

### Admin Panel

Access the admin panel at `http://127.0.0.1:8000/admin/`

Use the superuser credentials created during setup to:
- Add/edit cities
- Manage buses, bins, and sensors
- View AQI history data

## Configuration

### Settings

Key settings in `smartcity/settings.py`:

- `DEBUG`: Set to `False` in production
- `ALLOWED_HOSTS`: Add your domain in production
- `OPENWEATHER_API_KEY`: Your OpenWeatherMap API key
- `REST_FRAMEWORK`: API pagination and rendering settings

### Logging

Logs are stored in `logs/django.log` and also displayed in the console.

## Development

### Running Tests

```bash
python manage.py test
```

### Creating Migrations

```bash
python manage.py makemigrations
python manage.py migrate
```

### Collecting Static Files

```bash
python manage.py collectstatic
```

## Production Deployment

### Important Security Steps

1. **Set `DEBUG = False`** in settings.py or `.env`
2. **Generate a new SECRET_KEY**:
   ```python
   from django.core.management.utils import get_random_secret_key
   print(get_random_secret_key())
   ```
3. **Update ALLOWED_HOSTS** with your domain
4. **Use a production database** (PostgreSQL recommended)
5. **Set up proper static file serving** (WhiteNoise or CDN)
6. **Use HTTPS** with SSL certificates
7. **Set up proper logging** and monitoring

### Recommended Production Stack

- **Web Server**: Gunicorn or uWSGI
- **Reverse Proxy**: Nginx
- **Database**: PostgreSQL
- **Process Manager**: Supervisor or systemd
- **Static Files**: WhiteNoise or AWS S3

## Troubleshooting

### Common Issues

1. **ModuleNotFoundError**: Make sure virtual environment is activated and dependencies are installed
2. **Database errors**: Run `python manage.py migrate`
3. **API key errors**: Verify your OpenWeatherMap API key in `.env`
4. **Map not loading**: Check internet connection (Leaflet tiles require internet)

### Logs

Check `logs/django.log` for detailed error messages and debugging information.

## Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Submit a pull request

## License

This project is open source and available under the MIT License.

## Support

For issues and questions, please open an issue on the repository.

## Acknowledgments

- OpenWeatherMap for air quality data
- Leaflet for mapping functionality
- Chart.js for data visualization
- Django and Django REST Framework communities

