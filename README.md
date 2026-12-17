# MEGAKENT — İstanbul Şehir Yönetimi

İstanbul'un 39 ilçesini temel alan, 3D harita üzerinde çalışan şehir yönetimi ve strateji simülasyonu. Ulaşım, trafik, konut ve deprem dönüşümü, su yönetimi, yeşil alan, çevre, sosyal hizmetler, bütçe, kurum teklifleri ve seçim döngüsü tek bir oynanabilir deneyimde birleşir.

## Oyunu çalıştırma

**En kolay yöntem:** `index.html` dosyasını modern bir tarayıcıda aç. Tarayıcı modül güvenliği nedeniyle yerel dosyada sorun çıkarırsa klasörde terminal açıp çalıştır:

```bash
python3 -m http.server 8000
```

Ardından `http://localhost:8000` adresini aç.

İlk açılışta Three.js modülleri ve yazı tipleri ücretsiz CDN üzerinden yüklenir; bu nedenle ilk yükleme için internet bağlantısı gerekir. Oyun içi ilerleme tarayıcının `localStorage` alanına otomatik kaydedilir.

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

## Model ve doğruluk notu

Oyun, gerçek İstanbul coğrafyasından ve kaynak ekranında listelenen kamuya açık göstergelerden esinlenen bir simülasyondur. Trafik ataması, nüfus değişimi, yatırım maliyetleri ve projelerin etkileri oyun dengesi için modellenmiştir; resmî belediye karar destek sistemi veya gerçek zamanlı operasyon verisi değildir. Haritadaki ilçe sınırları ve ana ulaşım koridorları gerçek coğrafyaya dayalıdır; yakın plan sokak dokusu temsilîdir.

## Teknik

- Three.js 0.170.0 ve MapControls (ES Modules)
- Vanilla JavaScript, HTML ve CSS
- WebGL 2/uyumlu modern tarayıcı
- Harici ücretli servis veya backend yok
