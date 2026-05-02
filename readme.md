Solar Storm Prediction
Proje Amacı

Bu projede NASA DONKI API kullanılarak güneş patlaması (solar flare) verilerinden Dünya’daki jeomanyetik fırtına seviyesi (Kp Index) tahmin edilmeye çalışılmıştır.
Bu çalışma bir regression problemidir.

Veri Kaynağı
NASA DONKI API
Endpointler:
/DONKI/FLR (Solar flare verisi)
/DONKI/GST (Geomagnetic storm verisi)

Proje Yapısı
Solar-Storm-Prediction/
│
├── data/
│   ├── solar_flares.csv
│   ├── kp_data.csv
│   ├── processed_flares.csv
│
├── src/
│   ├── api_fetch.py
│   ├── preprocessing.py
│   ├── train.py
│
├── notebooks/
│   └── eda.py
│
├── README.md

Veri İşleme
beginTime ve endTime datetime formatına çevrildi
Flare süresi hesaplandı (duration_minutes)
Flare sınıfı sayısallaştırıldı:
C = 1
M = 5
X = 10
Kp verisi ile tarih bazlı birleştirme yapıldı
Eksik veriler temizlendi
Feature Engineering

Kullanılan featurelar:
flare_strength
duration_minutes

Ek olarak zaman gecikmesini modellemek için:
kp_future = kp_index.shift(-1)
Bu sayede model, gelecekteki fırtınayı tahmin etmeye çalışmaktadır.

Model
Linear Regression kullanıldı

Featurelar:

flare_strength
duration_minutes

Target:
kp_future
Train/Test Split
Train size: 62
Test size: 16
Sonuçlar
MAE: 0.2706
R2: -0.065
Train score: 0.0097
Test score: -0.065

Sonuç Analizi
R2 değerinin negatif olması, modelin ortalama tahminden daha kötü performans gösterdiğini ifade eder.
Lag eklenmeden önce R2 yaklaşık -1.17 iken, lag eklendikten sonra -0.065 seviyesine yükselmiştir.
Bu durum, zaman gecikmesinin problemde önemli bir faktör olduğunu göstermektedir.

Model Performansının Düşük Olma Nedenleri
Kullanılan feature sayısı sınırlıdır
Veri seti küçüktür
Solar flare ile geomagnetic storm arasında gecikmeli ve karmaşık bir ilişki vardır
Linear regression modeli bu ilişkiyi tam olarak temsil edememektedir

Geliştirme Önerileri
Daha fazla feature eklenebilir (zaman, frekans, yoğunluk)
Time series yaklaşımı kullanılabilir
Farklı modeller denenebilir (Random Forest, XGBoost)
Feature importance analizi yapılabilir
Anomaly detection ile uç değerler analiz edilebilir

Genel Değerlendirme
Bu proje, veri çekme, veri işleme, feature engineering ve modelleme adımlarını içeren uçtan uca bir makine öğrenmesi pipeline örneğidir.

Model performansı düşük olsa da, problemin doğası ve veri sınırlılıkları doğru şekilde analiz edilmiştir.