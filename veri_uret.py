# Sentetik ucus gecikme veri seti uretir (300 ucus).
# Gercek veri degildir; gecikme suresi asagidaki kurallara gore + rastgele gurultu ile olusturulur.
# Calistirma: python veri_uret.py  ->  ucus_gecikme.xlsx

import numpy as np
import pandas as pd

np.random.seed(42)
n = 300

havayolu = np.random.choice(["THY", "Pegasus", "AnadoluJet", "SunExpress", "Corendon"], n, p=[0.3, 0.25, 0.2, 0.15, 0.1])
havalimani = np.random.choice(["IST", "SAW", "ESB", "AYT", "ADB", "TZX"], n, p=[0.28, 0.24, 0.16, 0.14, 0.12, 0.06])
ucus_tipi = np.random.choice(["İç Hat", "Dış Hat"], n, p=[0.6, 0.4])
sezon = np.random.choice(["İlkbahar", "Yaz", "Sonbahar", "Kış"], n)

# hava durumu sezona bagli
hava = []
for s in sezon:
    if s == "Kış":
        hava.append(np.random.choice(["Açık", "Bulutlu", "Yağmurlu", "Karlı", "Fırtınalı"], p=[0.2, 0.2, 0.15, 0.35, 0.1]))
    elif s == "Yaz":
        hava.append(np.random.choice(["Açık", "Bulutlu", "Yağmurlu", "Fırtınalı"], p=[0.65, 0.15, 0.1, 0.1]))
    else:
        hava.append(np.random.choice(["Açık", "Bulutlu", "Yağmurlu", "Karlı", "Fırtınalı"], p=[0.35, 0.25, 0.3, 0.05, 0.05]))
hava = np.array(hava, dtype=object)

yogunluk = np.random.choice(["Çok Az", "Az", "Orta", "Yüksek", "Çok Yüksek"], n, p=[0.1, 0.2, 0.35, 0.25, 0.1])
ucak_yasi = np.random.choice(["Yeni (0-5 yıl)", "Orta (6-10 yıl)", "Eski (11-20 yıl)", "Çok Eski (20+ yıl)"], n, p=[0.3, 0.35, 0.25, 0.1])

# bakim durumu ucak yasina bagli
bakim = []
for y in ucak_yasi:
    if y.startswith("Yeni"):
        bakim.append(np.random.choice(["Mükemmel", "İyi", "Normal", "Dikkat"], p=[0.35, 0.4, 0.2, 0.05]))
    elif y.startswith("Orta"):
        bakim.append(np.random.choice(["Mükemmel", "İyi", "Normal", "Dikkat", "Kritik"], p=[0.15, 0.4, 0.35, 0.07, 0.03]))
    else:
        bakim.append(np.random.choice(["İyi", "Normal", "Dikkat", "Kritik"], p=[0.25, 0.4, 0.2, 0.15]))
bakim = np.array(bakim, dtype=object)

# sayisal sutunlar
sure = np.where(ucus_tipi == "İç Hat", np.random.normal(75, 18, n), np.random.normal(150, 40, n)).round()
yolcu = np.clip(np.random.normal(158, 35, n), 40, 240).round()
bagaj = (yolcu * np.random.normal(16.5, 2.5, n)).round(1)

# gecikme suresi (dakika): kurallar + gurultu
hava_etki = {"Açık": 0, "Bulutlu": 6, "Yağmurlu": 18, "Karlı": 40, "Fırtınalı": 55}
bakim_etki = {"Mükemmel": 0, "İyi": 4, "Normal": 9, "Dikkat": 22, "Kritik": 40}
yogunluk_etki = {"Çok Az": 0, "Az": 4, "Orta": 9, "Yüksek": 16, "Çok Yüksek": 25}
sezon_etki = {"İlkbahar": 0, "Yaz": 10, "Sonbahar": 2, "Kış": 8}
havalimani_etki = {"IST": 8, "SAW": 10, "ESB": 3, "AYT": 6, "ADB": 2, "TZX": 0}

gecikme = (
    15
    + np.array([hava_etki[h] for h in hava])
    + np.array([bakim_etki[b] for b in bakim])
    + np.array([yogunluk_etki[y] for y in yogunluk])
    + np.array([sezon_etki[s] for s in sezon])
    + np.array([havalimani_etki[h] for h in havalimani])
    + 0.05 * (yolcu - 158)
    + np.random.normal(0, 14, n)
)
gecikme = np.clip(gecikme, 0, None).round()
gecikme[np.random.choice(n, 4, replace=False)] = 0  # zamaninda kalkan birkac ucus

df = pd.DataFrame({
    "Havayolu": havayolu,
    "Kalkış Havalimanı": havalimani,
    "Uçuş Tipi": ucus_tipi,
    "Hava Durumu": hava,
    "Yolcu Yoğunluğu": yogunluk,
    "Uçak Yaşı": ucak_yasi,
    "Bakım Durumu": bakim,
    "Sezon": sezon,
    "Planlanan Süre": sure,
    "Yolcu Sayısı": yolcu,
    "Bagaj Ağırlığı": bagaj,
    "Gecikme Süresi": gecikme,
})

# birkac aykiri deger (IQR adimini denemek icin)
df.loc[np.random.choice(n, 3, replace=False), "Planlanan Süre"] = [420, 395, 15]
df.loc[np.random.choice(n, 2, replace=False), "Bagaj Ağırlığı"] = [7800, 6900]

# eksik degerler
for sutun, adet in [("Hava Durumu", 18), ("Bakım Durumu", 15), ("Planlanan Süre", 24),
                    ("Yolcu Sayısı", 21), ("Bagaj Ağırlığı", 30)]:
    df.loc[np.random.choice(n, adet, replace=False), sutun] = np.nan

df.to_excel("ucus_gecikme.xlsx", index=False)
print(df.shape)
print(df.head())
