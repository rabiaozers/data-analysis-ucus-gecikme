# Uçuş Gecikme Süresi Tahmini

300 uçuşluk bir veri setinde veri temizleme adımlarını uyguladım ve gecikme süresini (dakika) doğrusal regresyonla tahmin ettim.

**Not:** Veri gerçek değil, sentetik. `veri_uret.py` ile ürettim: gecikme süresi hava durumu, bakım durumu, yolcu yoğunluğu, sezon ve havalimanına göre belirlenen kurallara rastgele gürültü eklenerek oluşturuldu. Eksik değerler ve birkaç aykırı değer de temizleme adımlarını denemek için bilerek eklendi.

## Adımlar

1. **Eksik değerler:** Hava Durumu boşlarını aynı sezonun en sık değeriyle, Bakım Durumu boşlarını aynı uçak yaşı grubunun en sık değeriyle, sayısal sütunları medyanla doldurdum.
2. **Kategorik sütunlar:** Uçuş Tipi'ni 0/1 yaptım, diğer metin sütunlarına one-hot encoding uyguladım.
3. **Aykırı değerler:** Planlanan Süre, Yolcu Sayısı ve Bagaj Ağırlığı'ndaki aykırı değerleri IQR sınırlarına kırptım.
4. **Hedef:** Gecikme Süresi'nin çarpıklığı düşük olduğu için log dönüşümü uygulamadım.
5. **Model:** %80 train / %20 test ayırdım, sayısal sütunları sadece train verisiyle ölçekledim, Linear Regression ve Random Forest denedim.

## Sonuçlar (test verisi, 60 uçuş)

| Model | MAE (dk) | R² |
|---|---|---|
| Herkese ortalamayı tahmin etmek | 19.3 | - |
| Linear Regression | 12.9 | 0.55 |
| Random Forest | 16.9 | 0.30 |

Linear Regression ortalama tahmine göre hatayı yaklaşık üçte bir azalttı. Random Forest daha kötü çıktı: veri toplamsal kurallarla üretildiği ve sadece 240 eğitim örneği olduğu için bu beklenen bir sonuç. En büyük katsayılar fırtınalı ve karlı hava, çok yüksek yolcu yoğunluğu ve kritik bakım durumu oldu; bunlar veriyi üretirken gecikmeyi en çok artırdığım faktörler.

![Gerçek ve tahmin](tahmin-gercek.png)

## Çalıştırma

```
pip install pandas numpy matplotlib scikit-learn openpyxl
python veri_uret.py
jupyter notebook ucus-gecikme.ipynb
```
