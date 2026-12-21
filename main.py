import os
from dotenv import load_dotenv
from google import genai
from google.genai import types

load_dotenv(override=True)
api_key = (os.getenv("GEMINI_API_KEY") or "").strip()
client = genai.Client(api_key=api_key)


def tek_makale_ozetle(dosya_yolu, dosya_adi):
    with open(dosya_yolu, "rb") as f:
        pdf_verisi = f.read()

    pdf_parcasi = types.Part.from_bytes(
        data=pdf_verisi,
        mime_type="application/pdf",
    )

    prompt = f"""
    Sen uzman bir akademisyensin. Ekli '{dosya_adi}' adlı makaleyi analiz et.
    Metnin yanı sıra içindeki tüm tabloları, grafikleri ve görselleri de dikkate al.
    Makalenin temel amacını, yöntemini, ana bulgularını ve varsa kaynakçasını içerecek şekilde
    kapsamlı, akıcı ve akademik bir Türkçe özet çıkar.
    """

    response = client.models.generate_content(
        model="gemini-3.5-flash-lite",
        contents=[pdf_parcasi, prompt],
    )
    return response.text


def ozetleri_birlestir_ve_yaz(ozetler):
    birlestirilmis = ""
    for i, (ad, ozet) in enumerate(ozetler, start=1):
        birlestirilmis += f"\n--- MAKALE {i} ({ad}) ÖZETİ ---\n{ozet}\n"

    prompt = f"""
    Sen uzman bir akademisyensin. Aşağıda {len(ozetler)} farklı makalenin ayrıntılı özetleri verilmiştir.
    Bu özetleri sentezleyerek ortak temaları ve farklılıkları tartışan,
    Başlık, Öz, Giriş, Karşılaştırmalı Tartışma, Sonuç ve Birleşik Kaynakça bölümlerinden oluşan
    YENİ bir derleme makalesi yaz.

    Özetler:
    {birlestirilmis}
    """
    response = client.models.generate_content(
        model="gemini-3.5-flash-lite",
        contents=prompt,
    )
    return response.text


def baslat():
    pdf_yollari = []
    print("En az 1, en fazla 3 PDF dosya yolu girin. Bitirmek için boş bırakıp Enter'a basın.")

    while len(pdf_yollari) < 3:
        yol = input(f"{len(pdf_yollari) + 1}. PDF dosya yolu: ").strip().strip('"').strip("'")
        if not yol:
            break
        if os.path.exists(yol) and yol.lower().endswith(".pdf"):
            pdf_yollari.append(yol)
        else:
            print("Geçersiz dosya yolu veya PDF değil, tekrar deneyin.")

    if not pdf_yollari:
        print("Hiç PDF girilmedi, program sonlandırıldı.")
        return

    ozetler = []
    for indeks, yol in enumerate(pdf_yollari, start=1):
        dosya_adi = os.path.basename(yol)
        saf_isim = os.path.splitext(dosya_adi)[0]
        print(f"\n'{dosya_adi}' okunuyor ve özetleniyor...")

        try:
            ozet = tek_makale_ozetle(yol, dosya_adi)
            ozetler.append((dosya_adi, ozet))

            ayri_dosya = f"ozet_{indeks}_{saf_isim}.md"
            with open(ayri_dosya, "w", encoding="utf-8") as f:
                f.write(ozet)
            print(f"-> Ayrı özet kaydedildi: {ayri_dosya}")
        except Exception as e:
            print(f"-> Hata: '{dosya_adi}' işlenirken sorun oluştu: {e}")

    if len(ozetler) > 1:
        print("\nÖzetler birleştirilip yeni sentez makale yazılıyor...")
        try:
            sentez = ozetleri_birlestir_ve_yaz(ozetler)
            with open("sentez_makale.md", "w", encoding="utf-8") as f:
                f.write(sentez)
            print("-> Sentez makale kaydedildi: sentez_makale.md")
        except Exception as e:
            print(f"-> Hata: Sentez makale oluşturulurken sorun oluştu: {e}")

    print("\nTüm işlemler tamamlandı!")


if __name__ == "__main__":
    baslat()