# Dosya Hash Kontrol Aracı Teknik Şartnamesi (`hash_check`)

Bu araç, kullanıcı tarafından yüklenen bir dosyanın veya doğrudan girilen bir kriptografik özet (hash) değerinin bilinen zararlı yazılımlar (malware) arasında yer alıp almadığını tespit eder.

## 1. Girdi (Input) Formatı
Sistem kullanıcıdan aşağıdaki parametreleri alır:
* **`hash_value`** *(String - Zorunlu)*: Kontrol edilecek dosyanın MD5, SHA-1 veya SHA-256 özet değeri.
* **`hash_type`** *(String - Opsiyonel)*: Özet algoritması türü (`md5`, `sha1`, `sha256`). Belirtilmezse karakter uzunluğuna göre otomatik tespit edilir (MD5: 32, SHA-1: 40, SHA-256: 64 karakter).

## 2. İşleyiş Mantığı (Backend Akışı)
1. **Format Doğrulama:** Girilen değerin geçerli bir hexadecimal (onaltılık) karakter dizisi olup olmadığı kontrol edilir. Geçersizse `400 Bad Request` hatası döndürülür.
2. **Önbellek (Cache) Kontrolü:** Daha önce sorgulanmış bir hash ise yerel veritabanından hızlı yanıt döndürülür.
3. **Tehdit İstihbaratı Sorgusu:** Yerel kayıtta yoksa harici tehdit istihbaratı API'leri (ör. VirusTotal, MalwareBazaar) üzerinden sorgulama yapılır.
4. **Risk Puanlama:** Zararlı tespit oranına göre `risk_scoring.md` kuralları uygulanır.

## 3. Çıktı (Output) Formatı
```json
{
  "hash": "44d88612fea8a8f36de82e1278abb02f",
  "hash_type": "md5",
  "status": "malicious",
  "detection_ratio": "58/72",
  "malware_family": "EICAR-Test-File",
  "risk_score": 90
}
```

## 4. Hata Durumları
* **Geçersiz Hash Uzunluğu:** `"Geçersiz hash formatı. Lütfen geçerli bir MD5, SHA-1 veya SHA-256 değeri girin."`
* **API Erişim Hatası:** `"Tehdit istihbaratı servisine şu an ulaşılamıyor, lütfen daha sonra tekrar deneyin."`
