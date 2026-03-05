# Arabic Linguist API

vLLM backend'ine istek atarak Arapça deşifre metinlerini düzenleyen uzman dilbilimci API asistanı.

## Özellikler
- **Uzmanlık:** Yazım hataları, yanlış hareke ve imla bozukluklarını düzeltir.
- **Güvenilirlik:** Metnin orijinal anlamını ve yapısını bozmaz.
- **Performans:** vLLM üzerinden hızlı çıkarım (inference) yapar.

## Kurulum

1. Depoyu klonlayın:
   ```bash
   git clone https://github.com/jarvistest2712/arabic-linguist-api.git
   cd arabic-linguist-api
   ```

2. Bağımlılıkları yükleyin:
   ```bash
   pip install -r requirements.txt
   ```

3. `.env` dosyasını oluşturun ve vLLM sunucu bilgilerinizi girin:
   ```bash
   cp .env.example .env
   ```

4. API'yi başlatın:
   ```bash
   python src/main.py
   ```

## Kullanım

### POST `/correct`
Metni düzeltmek için kullanılır.

**İstek Body:**
```json
{
  "text": "Arapça deşifre metni buraya"
}
```

**Cevap:**
```json
{
  "original_text": "...",
  "corrected_text": "..."
}
```

## Lisans
MIT
