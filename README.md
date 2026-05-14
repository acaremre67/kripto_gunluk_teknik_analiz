# kripto_gunluk_teknik_analiz

Kripto para yatırımcılarının gerçek zamanlı piyasa verilerine dayalı AL/SAT kararlarını destekleyen, nesne tabanlı programlama (OOP) ilkelerine uygun olarak geliştirilmiş modüler bir Python uygulamasıdır[cite: 7]. 

Bu proje, Kastamonu Üniversitesi Tosya MYO Programlama II dersi dönem sonu projesi olarak geliştirilmiştir[cite: 4, 6].

---

## 🚀 Özellikler

**Gerçek Zamanlı Analiz:** Tkinter tabanlı grafiksel arayüz üzerinden istenilen kripto para sembolü (ör. BTC-USD) girilerek anlık analiz yapılabilir[cite: 9, 17].
* **Otomatik İndikatör Hesaplama:** `yfinance` kütüphanesi ile son 24 saate ait saatlik kapanış fiyatları çekilir ve üç temel teknik indikatör (RSI, MACD, EMA) otomatik olarak hesaplanır[cite: 8, 17].
* **Karar Motoru:** Her indikatör bağımsız bir sinyal üretir ve sistem "çoğunluk oylaması" mantığıyla nihai bir AL/SAT kararı çıkarır[cite: 8].
* **Modüler Mimari:** Veri çekme, indikatör hesaplama, karar verme ve arayüz birbirinden bağımsız modüllere ayrılarak Tek Sorumluluk İlkesi (SRP) benimsenmiştir[cite: 31, 32].

---

## 🛠️ Kullanılan Teknolojiler

* **Dil:** Python 3 [cite: 4]
* **Arayüz:** Tkinter [cite: 4]
* **Veri Çekme:** yfinance [cite: 4]
* **Veri İşleme:** pandas [cite: 4]

---

## 📊 Teknik İndikatörler ve Karar Mekanizması

Uygulama analiz yaparken aşağıdaki indikatörleri kullanır:

1. **RSI (14 Periyot):** Göreceli Güç Endeksi. [cite_start]RSI < 30 ise aşırı satım (AL sinyali), RSI > 70 ise aşırı alım (SAT sinyali) üretir[cite: 22].
2. **MACD (12/26/9):** Momentum göstergesi. [cite_start]MACD çizgisi sinyal çizgisini yukarı keserse AL, aşağı keserse SAT sinyali verir[cite: 22].
3. **EMA (12 Periyot):** Üssel Hareketli Ortalama. [cite_start]Son fiyat EMA'nın üzerindeyse AL, altındaysa SAT sinyali verir[cite: 22].

**Sonuç Kararı:**
Üç indikatörden elde edilen sinyaller birleştirilir ve yanıltıcı sinyalleri filtrelemek adına çoğunluk oylamasına başvurulur[cite: 24, 28]:
* **En az 2 AL sinyali** → `GÜÇLÜ AL` [cite: 25]
* **En az 2 SAT sinyali** → `GÜÇLÜ SAT` [cite: 26]
* **Eşitlik durumu** → `NÖTR` [cite: 27]

---

## 🏗️ Proje Mimarisi (OOP Uygulamaları)

[cite_start]Projede Nesne Tabanlı Programlamanın beş temel ilkesi aktif olarak kullanılmıştır[cite: 46]:

* **Soyutlama (Abstraction):** `Indicator` sınıfı `ABC` modülünden türetilmiş ve `calculate()` ile `generate_signal()` metodları zorunlu kılınmıştır[cite: 47].
* **Kalıtım (Inheritance):** RSI, MACD ve EMA sınıfları temel `Indicator` sınıfından miras alarak kod tekrarını önler[cite: 47].
* **Kapsülleme (Encapsulation):** Sınıflar hesaplama mantığını gizler; ana karar motoru sadece sonuç sinyalini ister[cite: 47].
* **Çok Biçimlilik (Polymorphism):** `SignalEngine`, 3 farklı indikatör nesnesini aynı isimli metodlarla çağırabilir[cite: 47].
* **Bileşim (Composition):** Ana pencere (MainWindow) veri sınıfını kapsarken, sinyal motoru indikatör nesnelerini bünyesinde barındırır[cite: 47].

---

## 🔮 Gelecek Geliştirmeler (To-Do)

* Matplotlib entegrasyonu ile fiyat ve indikatör grafiklerinin arayüze eklenmesi[cite: 71].
* Birden fazla kripto paranın aynı anda karşılaştırılması[cite: 72].
* GÜÇLÜ AL / GÜÇLÜ SAT durumları için masaüstü veya e-posta bildirim sistemi[cite: 73].
* Geçmiş sinyal verilerinin ve başarı oranlarının SQLite veritabanı ile kaydedilmesi[cite: 74].
* Bollinger Bantları ve Stochastic RSI gibi ek göstergelerin sisteme dahil edilmesi[cite: 75].

---

## 👨‍💻 Geliştiriciler

* **Berat Pulat** (No: 255814006) — Kullanıcı Arayüzü Geliştirmesi [cite: 4, 68]
* **Emre Acar** (No: 255814031) — Core, İndikatörler ve Genel Mimari [cite: 4, 68]

> **Kurum:** Kastamonu Üniversitesi · Tosya MYO [cite: 4]
> **Ders:** Programlama II [cite: 4]
