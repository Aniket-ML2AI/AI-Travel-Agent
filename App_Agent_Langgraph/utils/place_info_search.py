import os
import json
from langchain_tavily import TavilySearch

class TavilyPlaceSearch:
    def __init__(self):
        self.api_key = os.environ.get('TAVILY_API_KEY')
        self.search_client = TavilySearch(api_key=self.api_key,topic="general", include_answer="advanced")

    def tavily_search_attractions(self,place:str) -> dict:
        results = self.search_client.invoke({"query": f"top attractive places in and around {place}"})
        if isinstance(results,dict) and results.get('answer'):
            return results['answer']
        return results

    def tavily_search_restaurants(self,place:str) -> dict:
        results = self.search_client.invoke({"query": f"what are the top 10 restaurants and eateries in and around {place}."})
        if isinstance(results,dict) and results.get('answer'):
            return results['answer']
        return results
    
    def tavily_search_activities(self,place:str) -> dict:
        results = self.search_client.invoke({"query": f"what are the top activities to do in and around {place}."})
        if isinstance(results,dict) and results.get('answer'):
            return results['answer']
        return results
    
    def tavily_search_transportation(self,place:str) -> dict:
        results = self.search_client.invoke({"query": f"what are the best transportation options to reach and get around {place}."})
        if isinstance(results,dict) and results.get('answer'):
            return results['answer']
        return results