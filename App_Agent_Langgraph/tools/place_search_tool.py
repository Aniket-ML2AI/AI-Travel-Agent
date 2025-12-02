import os
from utils.place_info_search import TavilyPlaceSearch
from typing import List
from langchain.tools import tool
from dotenv import load_dotenv

class PlaceSearchTool:
    def __init__(self):
        load_dotenv()
        self.tavily_search = TavilyPlaceSearch()
        self.place_search_tool_list = self._setup_tools()
    
    def _setup_tools(self) -> List:
        @tool
        def search_attractions(place:str) -> str:
            """Search for top attractions in a place"""
            try:
                results = self.tavily_search.tavily_search_attractions(place=place)
                return results if results else f"No attractions found for {place}."
            except Exception as e:
                return f"Error occurred while searching for attractions in {place}: {e}"
            
        @tool
        def search_restaurants(place:str) -> str:
            """Search for top restaurants in a place"""
            try:
                results = self.tavily_search.tavily_search_restaurants(place=place)
                return results if results else f"No restaurants found for {place}."
            except Exception as e:
                return f"Error occurred while searching for restaurants in {place}: {e}"
        
        @tool
        def search_activities(place:str) -> str:
            """Search for top activities in a place"""
            try:
                results = self.tavily_search.tavily_search_activities(place=place)
                return results if results else f"No activities found for {place}."
            except Exception as e:
                return f"Error occurred while searching for activities in {place}: {e}"
        
        @tool
        def search_transportation(place:str) -> str:
            """Search for best transportation options in a place"""
            try:
                results = self.tavily_search.tavily_search_transportation(place=place)
                return results if results else f"No transportation options found for {place}."
            except Exception as e:
                return f"Error occurred while searching for transportation in {place}: {e}"
        return [search_attractions,search_activities,search_restaurants,search_transportation]