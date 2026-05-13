import tkinter as tk
from tkinter import messagebox  
from core.price_data import PriceData
from core.signal_engine import SignalEngine

class MainWindow(tk.Tk):
    def __init__(self):
        super().__init__()  
        self.title("Kripto Günlük Teknik Analiz")  
        self.data = PriceData()       
        self.resizable(False, False)  
        self.center_window(350, 250) 
        self.create_widgets()        

    def center_window(self, width, height):
        screen_width = self.winfo_screenwidth()     
        screen_height = self.winfo_screenheight()   
        x = int((screen_width / 2) - (width / 2))   
        y = int((screen_height / 2) - (height / 2)) 
        self.geometry(f"{width}x{height}+{x}+{y}") 

    def create_widgets(self):
        tk.Label(self, text="Coin Sembolü (örn: BTC-USD)").pack(pady=5)
        self.symbol_entry = tk.Entry(self)
        self.symbol_entry.insert(0, "BTC-USD")  
        self.symbol_entry.pack(pady=5)
        tk.Button(self, text="Analiz Et", command=self.run_analysis).pack(pady=15)
        self.output_label = tk.Label(self, text="Henüz analiz yapılmadı", fg="gray")
        self.output_label.pack(pady=15)

    def run_analysis(self):
        symbol = self.symbol_entry.get().strip()    
        if not symbol:                               
            messagebox.showwarning("Uyarı", "Lütfen bir coin sembolü girin (örnek: BTC-USD)")
            return

        self.data.symbol = symbol
        prices = self.data.fetch_data()
        if not prices:                              
            messagebox.showerror("Hata", "Veri alınamadı.")
            return

        engine = SignalEngine(self.data.prices)
        result = engine.analyze()                   
        text = "\n".join([f"{k}: {v}" for k, v in result.items()])

        color = (
            "green" if "AL" in result["GENEL"]
            else "red" if "SAT" in result["GENEL"]
            else "gray"
        )

        self.output_label.config(text=text, fg=color)