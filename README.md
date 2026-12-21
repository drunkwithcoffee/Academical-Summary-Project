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
   git clone https://github.com/drunkwithcoffee/Academical-Summary-Project.git
   cd Academical-Summary-Project
   ```

