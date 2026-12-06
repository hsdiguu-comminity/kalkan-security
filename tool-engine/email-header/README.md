# E-posta Başlığı (Email Header) Analiz Kuralları

Bu modül, gelen e-postaların oltalama (phishing) veya kimlik sahteciliği (spoofing) içerip içermediğini tespit etmek amacıyla başlık bilgilerini denetler.

## Kontrol Edilen Kriterler

1. **SPF (Sender Policy Framework):** E-postayı gönderen sunucunun, ilgili alan adı (domain) adına mail gönderme yetkisi olup olmadığını doğrular.
2. **DKIM (DomainKeys Identified Mail):** E-postanın dijital imzasını kontrol ederek mesajın iletim sırasında değiştirilmediğini garanti eder.
3. **DMARC (Domain-based Message Authentication, Reporting, and Conformance):** SPF ve DKIM kontrollerinin alan adı sahibinin belirlediği güvenlik politikasıyla uyumlu olup olmadığını denetler.
4. **Gönderici Tutarsızlığı (Sender Mismatch):** Kullanıcının gördüğü gönderici adresi (`From`) ile e-postanın gerçek dönüş/yanıt adresleri (`Return-Path`, `Reply-To`) arasındaki alan adı farklarını yakalar.

## Kural Yapısı (`checks.yaml`)
Tüm kurallar `checks.yaml` dosyasında tanımlanmıştır. Backend servisi bu dosyayı okuyarak her başarısız kontrol için belirlenen `risk_score` değerini toplam puana ekler.
