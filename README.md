# MEGAKENT — İstanbul Şehir Yönetimi

İstanbul'un 39 ilçesini temel alan, Marmara kıyı ve liman atmosferini öne çıkaran 3D şehir yönetimi ve strateji simülasyonu. Ulaşım, trafik, konut ve deprem dönüşümü, su yönetimi, yeşil alan, çevre, sosyal hizmetler, bütçe, kurum teklifleri ve seçim döngüsü tek bir oynanabilir deneyimde birleşir.

## Oyunu çalıştırma

**En kolay yöntem:** `index.html` dosyasını modern bir tarayıcıda aç. Tarayıcı modül güvenliği nedeniyle yerel dosyada sorun çıkarırsa klasörde terminal açıp çalıştır:

```bash
python3 -m http.server 8000
```

Ardından `http://localhost:8000` adresini aç.

İlk açılışta Three.js modülleri ücretsiz CDN üzerinden yüklenir; bu nedenle ilk yükleme için internet bağlantısı gerekir. Oyun içi ilerleme tarayıcının `localStorage` alanına otomatik kaydedilir.

## GitHub Pages ile yayınlama

1. GitHub'da yeni bir **Public** repository oluştur.
2. Bu klasörün içindeki dosya ve klasörleri repository'nin kök dizinine yükle. `index.html` kökte bulunmalı.
3. Repository → **Settings → Pages** bölümüne gir.
4. **Deploy from a branch** seç; branch olarak `main`, klasör olarak `/ (root)` seç ve kaydet.
5. GitHub Pages'in verdiği adresi aç. İlk yükleme birkaç dakika sürebilir.

Oyun herhangi bir ücretli API, ücretli servis veya lisans anahtarı gerektirmez. Three.js ve Google Fonts ücretsiz CDN üzerinden kullanılır. GitHub Pages barındırması herkese açık repository'lerde ücretsizdir.

## Kayıt sistemi

- Oyun ilerlemesi otomatik olarak bu tarayıcıya kaydedilir.
- Ana menüden **Kaydı dışa aktar** ile JSON yedeği indirebilirsin.
- **Kaydı içe aktar** ile başka cihazdaki veya önceki yedeği geri yükleyebilirsin.
- `Ctrl + S` / `⌘ + S` oyunu elle kaydeder.
- Tarayıcı verilerini temizlemek, yerel kaydı silebilir. Düzenli yedek al.

## Kontroller

- Sol araç çubuğu: ulaşım, konut/depreme hazırlık, su, çevre, sosyal hizmetler ve veri panelleri.
- Haritaya dokun/tıkla: ilçe seçimi ve ilçe detayları.
- Sürükle: haritayı kaydır. Tekerlek veya iki parmak: yakınlaş/uzaklaş.
- Sağ üst: duraklat, normal hız, hızlı simülasyon.
- Alt bölüm: bir sonraki çeyreğe geç.
- `Space`: oynat/duraklat. `1`: normal hız. `2`: hızlı.

## Kaynak kod ve veri

- `index.html`: GitHub Pages'in doğrudan sunduğu, derlenmiş oyun.
- `kaynak/src.html`: oyun mantığı, 3D sahne ve arayüz.
- `kaynak/districts.json`: 39 ilçe için oyun geometrileri.
- `kaynak/build.py`: kaynaklardan `index.html` üretir.
- `assets/favicon.svg`: oyun simgesi.
- `manifest.webmanifest`: ana ekrana ekleme / web uygulaması tanımı.

Kaynakta değişiklik yaptıktan sonra:

```bash
python3 kaynak/build.py
```

## Görsel ve performans hedefleri

- Marmara kıyı şeridi, deniz, Ambarlı–Haydarpaşa–Tuzla liman/tersane odakları ve konteyner terminalleri 3B sahneye eklendi. Terminal ekipmanları görsel simülasyondur; gerçek tesis yerleşim planı veya mühendislik modeli değildir.
- Kalite otomatik olarak cihaz sınıfına göre seçilir. Düşük profilde daha az bina/ağaç, düşük piksel oranı ve 30 FPS hedefi; orta profilde 40 FPS; yüksek profilde 60 FPS hedefi kullanılır.
- Nesneler instanced mesh ile çizilir; gölgeler varsayılan olarak kapalıdır. Bu tercih düşük ve orta sınıf GPU'larda yükü azaltır.
- Gerçek performans cihaz, tarayıcı, GPU sürücüsü ve ısınmaya bağlıdır. “Her sistemde kusursuz” garantisi verilemez; düşük kalite profili uyumluluk ve akıcılık için tasarlanmıştır.

## Veri kaynakları ve doğruluk

- İlçe nüfusları: TÜİK, 31 Aralık 2025 ADNKS sonuçları. İstanbul toplamı 15.754.053 olarak alınmıştır. İlçe değerleri 2025 tablosuyla eşleştirilmiştir.
- İlçe sınırları: projedeki `kaynak/districts.json` içindeki geometri. Bu sürümde geometriye ait özgün indirme kaynağı ve lisans metaverisi doğrulanamadığı için resmî kadastro sınırı olarak sunulmaz.
- Deprem tehlikesi: AFAD Türkiye Deprem Tehlike Haritası yalnızca referans kaynaktır. Oyun içi risk ve dönüşüm puanları resmî parsel/zemin etüdü değildir.
- Liman adları ve coğrafi referanslar: Ambarlı, Haydarpaşa ve Tuzla. Konteyner sahaları, vinçler ve gemiler görsel temsildir.
- Trafik akışı, bina yoğunluğu/yükseklikleri, ekonomik göstergeler ve yatırım sonuçları oyun simülasyonudur; canlı sensör verisi değildir.

Resmî ve lisans bilgileri:
- TÜİK ADNKS 2025: https://veriportali.tuik.gov.tr/Bulten/Index?p=Adrese-Dayali-Nufus-Kayit-Sistemi-Sonuclari-2025-53899
- İBB Açık Veri Portalı: https://data.ibb.gov.tr/
- AFAD Türkiye Deprem Tehlike Haritası: https://afad.gov.tr/turkiye-deprem-tehlike-haritasi
- OpenStreetMap lisansı: https://www.openstreetmap.org/copyright/en

## Model ve doğruluk notu

Oyun, gerçek İstanbul coğrafyasından ve kaynak ekranında listelenen kamuya açık göstergelerden esinlenen bir simülasyondur. Trafik ataması, nüfus değişimi, yatırım maliyetleri ve projelerin etkileri oyun dengesi için modellenmiştir; resmî belediye karar destek sistemi veya gerçek zamanlı operasyon verisi değildir. Haritadaki ilçe sınırları ve ana ulaşım koridorları gerçek coğrafyaya dayalıdır; yakın plan sokak dokusu temsilîdir.

## Teknik

- Three.js 0.170.0 ve MapControls (ES Modules)
- Vanilla JavaScript, HTML ve CSS
- WebGL 2/uyumlu modern tarayıcı
- Harici ücretli servis veya backend yok
