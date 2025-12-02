from utils.calculator import Calculator
from typing import List
from langchain.tools import tool

class CalculatorTool:
    def __init__(self):
        self.Calculator = Calculator()
        self.calculator_tool_list = self._setup_tools()

    def _setup_tools(self) -> List:
        @tool
        def estimate_total_hotel_cost(price_per_night:float,total_days:int) -> float:
            """Estimate the total cost of a hotel stay."""
            return self.Calculator.multiply(price_per_night, total_days)
        
        @tool
        def calculate_total_expense(*expenses:float) -> float:
            """Calculate the total expense from a list of expenses."""
            return self.Calculator.calculate_total(*expenses)
        
        @tool
        def calculate_daily_budget(total_budget:float,days:int) -> float:
            """Calculate the daily budget given a total budget and number of days."""
            return self.Calculator.calculate_daily_budget(total_budget, days)
        
        return [estimate_total_hotel_cost, calculate_total_expense, calculate_daily_budget]