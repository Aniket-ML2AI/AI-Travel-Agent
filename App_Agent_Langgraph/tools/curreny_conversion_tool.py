import os
from utils.currency_converter import CurrencyConverter
from typing import List
from langchain.tools import tool
from dotenv import load_dotenv

class CurrencyConversionTool:
    def __init__(self):
        load_dotenv()
        self.api_key = os.environ.get('EXCHANGE_API_KEY')
        self.converter = CurrencyConverter(api_key=self.api_key)
        self.currency_tool_list = self._setup_tools()

    def _setup_tools(self) -> List:
        """Setup all tools for the currency converter tool"""
        @tool
        def convert_currency(amount:float, from_currency:str, to_currency:str) -> str:
            """Convert amount from one currency to another"""
            try:
                converted_amount = self.converter.convert(amount, from_currency, to_currency)
                return f"{amount} {from_currency} is approximately {converted_amount:.2f} {to_currency}."
            except Exception as e:
                return f"Error occurred during currency conversion: {e}"

        return [convert_currency]