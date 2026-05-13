from abc import ABC, abstractmethod

class Indicator(ABC):
    def __init__(self, prices):
        self.prices = prices 
        self.value = None     
        self.signal = None   

    @abstractmethod
    def calculate(self):
        pass  

    @abstractmethod
    def generate_signal(self):
        pass