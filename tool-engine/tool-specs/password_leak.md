# Parola Sızıntı Kontrol Aracı Teknik Şartnamesi (`password_leak`)

Bu araç, kullanıcının girdiği bir parolanın veya e-posta adresinin daha önce gerçekleşen veri ihlallerinde (data breach) sızdırılıp sızdırılmadığını güvenli bir şekilde kontrol eder.

## 1. Girdi (Input) Formatı
* **`password`** *(String - Zorunlu)*: Kontrol edilecek parola değeri. (Güvenlik gereği açık metin olarak sunucuda saklanmaz ve loglanmaz).

## 2. Güvenlik ve Gizlilik Kuralı (`k-Anonymity` Protokolü)
Kullanıcının parolasını dış servislere açık şekilde göndermemek için **k-Anonymity** yöntemi uygulanır:
1. Kullanıcının girdiği parolanın **SHA-1** özeti (hash) hesaplanır.
2. Oluşan 40 karakterlik hash değerinin **yalnızca ilk 5 karakteri** (*prefix*) harici API'ye (ör. Have I Been Pwned Pwned Passwords API) gönderilir.
3. API'den dönen eşleşen hash listesi yerel olarak kontrol edilir; kalan 35 karakter listede varsa parolanın sızdırıldığı doğrulanır.

## 3. Çıktı (Output) Formatı
```json
{
  "is_leaked": true,
  "leak_count": 14520,
  "severity": "Kritik",
  "risk_score": 85,
  "recommendation": "Bu parola bilinen veri sızıntılarında yer almaktadır. Lütfen derhal değiştirin."
}
```

## 4. Hata ve İstisna Durumları
* **Boş Girdi:** `"Parola alanı boş bırakılamaz."`
* **Sızıntı Bulunamadı:** `is_leaked: false`, `leak_count: 0`, `risk_score: 0` olarak güvenli yanıt döndürülür.
