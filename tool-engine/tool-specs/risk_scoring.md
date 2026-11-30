# Risk Puanlama ve Değerlendirme Mantığı (`risk_scoring`)

Bu doküman, güvenlik analiz araçlarından (E-posta Başlığı, Dosya Hash ve Parola Sızıntı kontrolleri) elde edilen bulguların nasıl puanlanacağını ve genel risk seviyesinin nasıl hesaplanacağını tanımlar.

## 1. Puanlama Kuralları ve Ağırlıklar
Her araçtan dönen bulgular `0` ile `100` arasında bir risk puanına dönüştürülür. Birden fazla bulgu varsa puanlar toplanır ve üst sınır **100** olarak sabitlenir (`min(toplam_puan, 100)`).

| Kontrol Türü | Bulgu / Durum | Risk Puanı |
| :--- | :--- | :---: |
| **E-posta Başlığı** | SPF Doğrulaması Başarısız (`fail` / `softfail`) | +25 |
| **E-posta Başlığı** | DKIM İmzası Başarısız veya Yok | +25 |
| **E-posta Başlığı** | DMARC Politikası Başarısız | +30 |
| **E-posta Başlığı** | Gönderici Adresi Tutarsızlığı (`From` != `Return-Path`) | +40 |
| **Dosya Hash** | Zararlı Yazılım Tespiti (Yüksek Tespit Oranı) | +90 |
| **Dosya Hash** | Şüpheli Dosya (Düşük Tespit Oranı) | +50 |
| **Parola Sızıntı** | Parola Veri İhlallerinde Bulundu | +85 |

## 2. Risk Seviyesi Sınıflandırması
Hesaplanan toplam puana göre kullanıcıya gösterilecek uyarı seviyesi aşağıdaki tabloya göre belirlenir:

* **0 - 29 Puan (Düşük Risk - Yeşil):** Belirgin bir tehdit tespit edilmedi. Standart güvenlik önlemleri yeterlidir.
* **30 - 69 Puan (Orta Risk - Sarı):** Şüpheli bulgular mevcut. Kullanıcının dikkatli olması ve kaynağın doğruluğunu teyit etmesi önerilir.
* **70 - 100 Puan (Yüksek / Kritik Risk - Kırmızı):** Ciddi güvenlik tehdidi tespit edildi. İşlemin durdurulması veya parolanın derhal değiştirilmesi gerekir.

## 3. Örnek Çıktı Formatı
```json
{
  "total_risk_score": 65,
  "risk_level": "Orta Risk",
  "color_code": "yellow",
  "triggered_rules": [
    "spf_check",
    "sender_mismatch"
  ]
}
```
