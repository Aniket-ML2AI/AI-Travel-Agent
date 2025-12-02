import os
from typing import List
from dotenv import load_dotenv
from langchain.tools import tool
from utils.weather_info import WeatherInfo

class WeatherInfoTool:
    def __init__(self):
        load_dotenv()
        self.api_key = os.environ.get('WEATHER_API_KEY')
        self.weather_service = WeatherInfo(api_key=self.api_key)
        self.weather_tool_list = self._setup_tools()

    def _setup_tools(self) -> List:
        """Setup all tools for the weather forecast tool"""
        @tool
        def get_current_weather(city:str)->str:
            """Get current weather for a city"""
            weather_data = self.weather_service.get_current_weather(place=city)
            if weather_data:
                description = weather_data['weather'][0]['description']
                temp = weather_data['main']['temp']
                humidity = weather_data['main']['humidity']
                wind_speed = weather_data['wind']['speed']
                return (f"Current weather in {city}:\n"
                        f"Description: {description}\n"
                        f"Temperature: {temp}K\n"
                        f"Humidity: {humidity}%\n"
                        f"Wind Speed: {wind_speed}m/s")
            else:
                return f"Could not retrieve weather data for {city}."
            
        @tool
        def get_forecast_weather(city:str)->str:
            """Get weather forecast for a city"""
            forecast_data = self.weather_service.get_forecast_weather(place=city)
            if forecast_data and 'list' in forecast_data:
                forecast_summary = []
                for i in range(len(forecast_data['list'])):
                    entry = forecast_data['list'][i]
                    date = entry['dt_txt'].split(' ')[0]
                    temp = entry['main']['temp']
                    desc = entry['weather'][0]['description']
                    forecast_summary.append(f"{date}: {desc}, Temp: {temp}°C")
                return f"5-day forecast for {city}:\n" + "\n".join(forecast_summary)
            return f"Could not retrieve forecast data for {city}."

        return [get_current_weather, get_forecast_weather]
                

                

