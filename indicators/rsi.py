from indicators.indicator_base import Indicator
import pandas as pd  

class RSI(Indicator):
    def __init__(self, prices, period=14):
        super().__init__(prices) 
        self.period = period      


    def calculate(self):
        delta = pd.Series(self.prices).diff()  
        gain = (delta.where(delta > 0, 0)).rolling(window=self.period).mean()  
        loss = (-delta.where(delta < 0, 0)).rolling(window=self.period).mean() 
        rs = gain / loss
        self.value = 100 - (100 / (1 + rs)).iloc[-1]  
        return self.value  

    def generate_signal(self):
        if self.value < 30:
            self.signal = "AL"
        elif self.value > 70:
            self.signal = "SAT"
        else:
            self.signal = "BEKLE"
        return self.signal  
