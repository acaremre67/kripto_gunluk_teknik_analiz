from indicators.rsi import RSI
from indicators.macd import MACD
from indicators.ema import EMA

class SignalEngine:
    def __init__(self, prices):
        self.prices = prices   
        self.results = {}       

    def analyze(self):
        rsi = RSI(self.prices)
        macd = MACD(self.prices)
        ema = EMA(self.prices)

        self.results["RSI"] = rsi.generate_signal() if not rsi.calculate() else rsi.generate_signal()
        self.results["MACD"] = macd.generate_signal() if not macd.calculate() else macd.generate_signal()
        self.results["EMA"] = ema.generate_signal() if not ema.calculate() else ema.generate_signal()

        al_count = list(self.results.values()).count("AL")
        sat_count = list(self.results.values()).count("SAT")

        if al_count >= 2:
            genel = "GÜÇLÜ AL"
        elif sat_count >= 2:
            genel = "GÜÇLÜ SAT"
        else:
            genel = "NÖTR"
        self.results["GENEL"] = genel

        return self.results
