from indicators.indicator_base import Indicator
import pandas as pd 

class EMA(Indicator):
    def __init__(self, prices, window=12):
        super().__init__(prices)    
        self.window = window        

    def calculate(self):
        self.value = pd.Series(self.prices).ewm(span=self.window, adjust=False).mean().iloc[-1]
        return self.value            

    def generate_signal(self):
        if self.prices[-1] > self.value:
            self.signal = "AL"
        elif self.prices[-1] < self.value:
            self.signal = "SAT"
        else:
            self.signal = "BEKLE"
        return self.signal       
