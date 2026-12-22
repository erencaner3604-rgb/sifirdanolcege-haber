# Sıfırdan Ölçeğe Haber

Girişimcilik, yatırım, yapay zekâ ve Ege iş dünyası haberlerini RSS akışlarından toplayan,
yapay zekâyla seçip kendi cümleleriyle özetleyen haber sitesi. GitHub Actions çalıştırır,
GitHub Pages yayınlar.

- **Her saat:** RSS'ler okunur, engelli listeleri uygulanır, site yenilenir.
- **09:00, 14:00, 19:00:** Gemini yeni haberleri süzer (ilgili mi, kategorisi, puanı 1-5, aynı
  olay var mı) ve 3 ve üstü puanlıları özetler.
- **Denetim:** Kaynakla art arda 8 kelime aynı olan, kaynağın başlığına çok benzeyen, uzun ya da
  kaynakta olmayan bir sayı içeren özet yayınlanmaz, yeniden yazdırılır.

## Beğenmediğin haberi kaldırma

- `engelli_kelimeler.txt`: kelime, ifade, bizim sayfanın linki ya da kaynağın linki (her satıra bir tane)
- `engelli_kaynaklar.txt`: kaynağın adı ya da adresi

Dosyayı GitHub'da açıp kalem simgesiyle düzenle, **Commit changes** de. Site birkaç dakikada yenilenir.

## Dosyalar

- `haber.py`: kaynaklar (`KAYNAKLAR`), ilk eleme (`ILK_ELEME`), yapay zekâ talimatları
  (`TALIMAT`, `OZET_TALIMATI`), saatler
- `tasarim/`: sayfa şablonları, stil ve kategori görselleri (`ciz.py` görselleri çizer)
- `veri/`: adaylar, kararlar ve yayınlanan özetler (otomatik güncellenir)

Gemini anahtarı depoda **Settings → Secrets and variables → Actions** altında `GEMINI_API_KEY`
adıyla durur; dosyalara yazılmaz. Kaynakların haber metni ve fotoğrafları depoya konmaz.
