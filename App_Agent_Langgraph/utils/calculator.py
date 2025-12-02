class Calculator:
    @staticmethod
    def multiply(a, b):
        return a * b
    
    @staticmethod
    def calculate_total(*x:float)->float:
        return sum(x)
    
    @staticmethod
    def calculate_daily_budget(total_budget:float,days:int)->float:
        if days <= 0:
            return 0
        return total_budget / days