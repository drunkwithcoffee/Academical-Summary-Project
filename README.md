# Akademik Makale Özetleyici ve Sentezleyici

Bu Python aracı, **Google Gemini API (`gemini-3.5-flash-lite`)** kullanarak 1 ila 3 adet akademik PDF makalesini analiz eder, her biri için ayrıntılı Türkçe özetler çıkarır ve birden fazla makale verildiğinde bunları karşılaştırmalı bir **derleme (sentez) makalesine** dönüştürür.

## Özellikler

- **Doğrudan PDF Analizi:** Metinlerin yanı sıra PDF içindeki tablo, grafik ve görselleri de dikkate alır.
- **Türkçe Dosya Adı Desteği:** Dosyaları doğrudan bayt (`types.Part.from_bytes`) olarak işlediği için Türkçe karakter içeren dosya adlarında sorun çıkarmaz.
- **Ayrı ve Birleşik Çıktılar:** Her makale için ayrı bir `.md` özeti oluşturur; 2 veya 3 makale girildiğinde ortak temaları ve farklılıkları tartışan `sentez_makale.md` dosyasını üretir.
- **Güvenli Yapılandırma:** API anahtarı `.env` dosyasında saklanır ve `.gitignore` ile korunur.

## Gereksinimler

- Python 3.9 veya üzeri
- Bir Google Gemini API anahtarı ([Google AI Studio](https://aistudio.google.com/api-keys) üzerinden alınabilir)

## Kurulum

1. **Depoyu klonlayın:**
   ```bash
   git clone [https://github.com/drunkwithcoffee/Academical-Summary-Project.git](https://github.com/drunkwithcoffee/Academical-Summary-Project.git)
   cd Academical-Summary-Project
   ```

2. **Gerekli kütüphaneleri kurun:**
   ```bash
   pip install -r requirements.txt
   ```

3. **Ortam değişkenlerini ayarlayın:**
   Proje ana dizininde `.env` adında bir dosya oluşturun ve API anahtarınızı ekleyin:
   ```env
   GEMINI_API_KEY=buraya_api_anahtarinizi_yapistirin
   ```

## Kullanım

Terminal veya PowerShell üzerinden betiği çalıştırın:

```bash
python main.py
```

- Program sizden en az 1, en fazla 3 PDF dosya yolu girmenizi ister (dosyayı doğrudan terminale sürükleyip bırakabilirsiniz).
- İşlemi erken bitirmek için boş bırakıp `Enter` tuşuna basabilirsiniz.

### Çıktı Dosyaları

- `ozet_1_<makale_adi>.md`, `ozet_2_<makale_adi>.md`, ... : Her makalenin ayrıntılı akademik özeti.
- `sentez_makale.md` : Birden fazla makale girildiğinde oluşturulan; Başlık, Öz, Giriş, Karşılaştırmalı Tartışma, Sonuç ve Birleşik Kaynakça bölümlerini içeren derleme makalesi.

## Güvenlik Notu

`.env` dosyanızı hiçbir zaman GitHub'a yüklemeyin. Bu dosya ve oluşturulan özet çıktıları `.gitignore` ile hariç tutulmuştur.
