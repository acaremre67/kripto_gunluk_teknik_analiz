import yfinance as yf
import pandas as pd

class PriceData:
    def __init__(self, symbol="BTC-USD", period="1d", interval="1h"):
        self.symbol = symbol        
        self.period = period       
        self.interval = interval   
        self.prices = []           

    def fetch_data(self):
        try:
            data = yf.download(
                tickers=self.symbol, 
                period=self.period,   
                interval=self.interval  
            )

            if data is None or data.empty:
                raise ValueError("Veri boş döndü veya alınamadı.")

            if isinstance(data.columns, pd.MultiIndex):
                close_cols = [col for col in data.columns if "Close" in col]
                if not close_cols:
                    raise ValueError("Close sütunu bulunamadı.")
                closes = data[close_cols[0]]
            else:
                if "Close" in data.columns:
                    closes = data["Close"]        
                elif "Adj Close" in data.columns:
                    closes = data["Adj Close"]      
                else:
                    raise ValueError("Close sütunu bulunamadı.")  

            closes = closes.dropna()
            self.prices = closes.tolist()
            print(f"✔ {self.symbol} için {len(self.prices)} günlük fiyat alındı.")
            return self.prices

        except Exception as e:
            print(f"Veri çekme hatası: {e}")
            return []
