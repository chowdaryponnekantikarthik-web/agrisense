import requests

# Default coordinates used (e.g., Central India for agricultural significance)
# We can eventually pass coordinates dynamically from the frontend.
DEFAULT_LAT = 21.1458
DEFAULT_LON = 79.0882

def fetch_weather_data(lat=DEFAULT_LAT, lon=DEFAULT_LON):
    """
    Fetches the current weather and 7-day forecast from Open-Meteo API.
    """
    url = (
        f"https://api.open-meteo.com/v1/forecast"
        f"?latitude={lat}&longitude={lon}"
        f"&current=temperature_2m,relative_humidity_2m,wind_speed_10m,precipitation"
        f"&hourly=temperature_2m,relative_humidity_2m"
        f"&daily=temperature_2m_max,temperature_2m_min,precipitation_sum,weather_code"
        f"&timezone=auto"
    )

    try:
        response = requests.get(url, timeout=5)
        response.raise_for_status()
        data = response.json()
        
        # Parse current weather
        current = data.get('current', {})
        current_weather = {
            'temperature': current.get('temperature_2m', 'N/A'),
            'humidity': current.get('relative_humidity_2m', 'N/A'),
            'wind_speed': current.get('wind_speed_10m', 'N/A'),
            'precipitation': current.get('precipitation', 'N/A')
        }
        
        # Parse forecast (7 days)
        daily = data.get('daily', {})
        dates = daily.get('time', [])
        max_temps = daily.get('temperature_2m_max', [])
        min_temps = daily.get('temperature_2m_min', [])
        precip_sums = daily.get('precipitation_sum', [])
        
        forecasts = []
        for i in range(len(dates)):
            forecasts.append({
                'date': dates[i],
                'max_temp': max_temps[i],
                'min_temp': min_temps[i],
                'precipitation': precip_sums[i]
            })
        # Parse hourly (next 24 hours for chart)
        hourly = data.get('hourly', {})
        h_times = hourly.get('time', [])[:24]
        h_temps = hourly.get('temperature_2m', [])[:24]
        h_humidity = hourly.get('relative_humidity_2m', [])[:24]
        
        # Format times 
        h_times_fmt = [t.split('T')[1] for t in h_times]

        chart_data = {
            'labels': h_times_fmt,
            'temps': h_temps,
            'humidity': h_humidity
        }
            
        return {'current': current_weather, 'forecasts': forecasts, 'chart_data': chart_data, 'location': {'lat': lat, 'lon': lon}}
        
    except Exception as e:
        print(f"Error fetching weather data: {e}")
        return None
