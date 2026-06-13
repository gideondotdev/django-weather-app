import requests
from django.http import JsonResponse

from django.shortcuts import render


API_KEY = "53fa78b53c1986581da62e30aa3bf73e"


# CURRENT WEATHER FUNCTION
def get_current_weather(city):

    url = (
        f"https://api.openweathermap.org/data/2.5/weather"
        f"?q={city}&appid=53fa78b53c1986581da62e30aa3bf73e&units=metric"
    )

    response = requests.get(url)

    data = response.json()

    if response.status_code == 200:

        return {
            "city": data["name"],
            "country": data["sys"]["country"],
            "temperature": data["main"]["temp"],
            "description": data["weather"][0]["description"],
            "icon": data["weather"][0]["icon"],
            "humidity": data["main"]["humidity"],
            "wind": data["wind"]["speed"],
            "pressure": data["main"]["pressure"],
        }

    return None


# 5-DAY FORECAST FUNCTION
def get_five_day_forecast(city):

    forecast_url = (
        f"https://api.openweathermap.org/data/2.5/forecast"
        f"?q={city}&appid=53fa78b53c1986581da62e30aa3bf73e&units=metric"
    )

    response = requests.get(forecast_url)

    data = response.json()

    forecast_list = []

    if response.status_code == 200:

        for item in data["list"][::8]:

            forecast = {
                "f_date": item["dt_txt"].split(" ")[0],
                "f_temperature": item["main"]["temp"],
                "f_description": item["weather"][0]["description"],
                "f_icon": item["weather"][0]["icon"],
                "f_humidity": item["main"]["humidity"],
                "f_wind": item["wind"]["speed"],
                "f_pressure": item["main"]["pressure"],
            }

            forecast_list.append(forecast)

            if len(forecast_list) == 5:
                break

    return forecast_list




# MAIN VIEW
def home(request):

    weather = None
    forecast = []
    city = ""

    if request.method == "POST":

        city = request.POST.get("city")

        weather = get_current_weather(city)

        forecast = get_five_day_forecast(city)

    return render(request, "weather.html", {
        "weather": weather,
        "forecast": forecast,
        "city": city,
    })

    
def weather_api(request):

    city = request.GET.get("city")

    if not city:

        return JsonResponse({
            "error": "City is required"
        }, status=400)

    weather = get_current_weather(city)

    forecast = get_five_day_forecast(city)

    return JsonResponse({
        "weather": weather,
        "forecast": forecast,
    })