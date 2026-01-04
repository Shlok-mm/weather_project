import requests
from django.shortcuts import render
from datetime import datetime

API_KEY = '4d97166220211204b73943ab1082395b'

def get_weather_by_city(city):
    url = f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={API_KEY}&units=metric"
    r = requests.get(url)
    if r.status_code == 200:
        d = r.json()
        return {
            'city': d['name'],
            'country': d['sys']['country'],
            'temperature': d['main']['temp'],
            'description': d['weather'][0]['description'],
            'icon': d['weather'][0]['icon']
        }
    return None

def get_weather_by_ip(request):
    try:
        ip_data = requests.get("https://ipinfo.io/json").json()
        city = ip_data.get('city', 'Delhi')
    except:
        city = 'Delhi'
    return get_weather_by_city(city), city

def get_5_day_forecast(city):
    url = f"https://api.openweathermap.org/data/2.5/forecast?q={city}&appid={API_KEY}&units=metric"
    r = requests.get(url)
    forecast_list = []
    if r.status_code == 200:
        data = r.json()
        for item in data['list']:
            if "12:00:00" in item['dt_txt']:  # Choose the forecast for noon
                forecast_list.append({
                    'date': datetime.strptime(item['dt_txt'], "%Y-%m-%d %H:%M:%S").strftime("%A"),
                    'temp': round(item['main']['temp']),
                    'description': item['weather'][0]['description'],
                    'icon': item['weather'][0]['icon']
                })
    return forecast_list[:5]  # Only next 5 days

def home(request):
    city_param = request.GET.get('city', '').strip()
    forecast_data = []

    if city_param:
        main_weather = get_weather_by_city(city_param)
        if main_weather:
            forecast_data = get_5_day_forecast(city_param)

            # Save recent searches to session
            recent = request.session.get('recent_cards', [])
            if all(card['city'] != main_weather['city'] for card in recent):
                recent.insert(0, main_weather)
                if len(recent) > 5:
                    recent = recent[:5]
                request.session['recent_cards'] = recent

            return render(request, 'weather/home.html', {
                'searched_weather': main_weather,
                'forecast_data': forecast_data,
                'recent_cards': request.session.get('recent_cards', [])
            })

    # Fallback: show current location
    current_weather, city = get_weather_by_ip(request)
    forecast_data = get_5_day_forecast(city)

    return render(request, 'weather/home.html', {
        'current_weather': current_weather,
        'forecast_data': forecast_data,
        'recent_cards': request.session.get('recent_cards', [])
    })
