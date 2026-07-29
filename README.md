# LM Studio Web İçerik Okuyucu

Verilen bir web sayfasının içeriğini çekip, **LM Studio** üzerinden çalıştırılan yerel bir LLM ile özetleyen/soru-cevap yapan hafif bir Flask uygulaması.

## Özellikler

- **Web okuma modülü** (`LMWEB.py`): Verilen URL'den sayfa içeriğinin çekilmesi ve LLM'e uygun hale getirilmesi.
- **Flask backend** (`flaskbackend.py`): Web arayüzü ile LLM katmanı arasındaki API/servis katmanı.
- **Statik arayüz** (`static/`): Kullanıcının URL girip yanıt aldığı basit ön yüz.

## Mimari

```
Kullanıcı ──► URL girer
      │
      ▼
LMWEB.py ──► web sayfası içeriğini çeker ve temizler
      │
      ▼
flaskbackend.py ──► içerikle birlikte LM Studio'daki yerel LLM'e istek gönderir
      │
      ▼
Özet / Yanıt ──► static arayüzde kullanıcıya gösterilir
```

## Kullanılan Teknolojiler

- Python, Flask
- LM Studio (yerel LLM sunucusu)
- Web içerik çekme/temizleme (scraping)

## Kurulum

```bash
git clone https://github.com/kahyaogl/LMstudioWebOkuyucu.git
cd LMstudioWebOkuyucu
pip install flask requests beautifulsoup4   # gerçek bağımlılıklarını requirements.txt'e ekle
python flaskbackend.py
```

LM Studio'nun yerelde çalışır durumda ve `LMWEB.py`/`flaskbackend.py` içindeki endpoint adresiyle eşleşir durumda olması gerekir.

## Kullanım

1. Uygulamayı başlatın.
2. Arayüzden bir web sayfası URL'i girin.
3. Sistem sayfa içeriğini çekip yerel LLM üzerinden özet/yanıt üretir.

## Notlar

> Bu README, repo dosya yapısına göre hazırlanmıştır. Kullandığın model adı, endpoint adresi ve bağımlılık listesi gibi detayları kendi bilgine göre tamamla.
