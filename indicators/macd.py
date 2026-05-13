from indicators.indicator_base import Indicator
import pandas as pd  

class MACD(Indicator):
    def __init__(self, prices, short=12, long=26, signal_line=9):
        super().__init__(prices)     
        self.short = short          
        self.long = long             
        self.signal_line = signal_line  

    def calculate(self):
        prices = pd.Series(self.prices)  
        ema_short = prices.ewm(span=self.short, adjust=False).mean()
        ema_long = prices.ewm(span=self.long, adjust=False).mean()
        macd_line = ema_short - ema_long
        signal = macd_line.ewm(span=self.signal_line, adjust=False).mean()
        self.value = macd_line.iloc[-1] - signal.iloc[-1]
        return self.value  

    def generate_signal(self):
        if self.value > 0:
            self.signal = "AL"
        elif self.value < 0:
            self.signal = "SAT"
        else:
            self.signal = "BEKLE"
        return self.signal  