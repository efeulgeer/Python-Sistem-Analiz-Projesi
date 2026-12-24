# Python-Sistem-Analiz-Projesi

## Proje Hakkında

Bu proje, Linux işletim sisteminde çalışan süreçleri analiz ederek CPU ve RAM kullanım oranlarını takip etmek amacıyla Python programlama dili kullanılarak geliştirilmiştir.

Program, sistemde çalışan süreçleri tarar, CPU kullanım oranlarını belirlenen eşik değerle karşılaştırır ve süreçlerin önem seviyelerini (LOW, MEDIUM, HIGH) belirler. Elde edilen sonuçları JSON formatında raporlar.

## Kullanılan Teknolojiler

- Python 3
- Linux
- JSON
- subprocess
- datetime

## Projenin Özellikleri

- Linux üzerinde çalışan süreçleri tarama.
- CPU ve RAM kullanım oranlarını görüntüleme.
- CPU kullanımını belirlenen eşik değere göre kontrol etme.
- Süreçleri LOW, MEDIUM ve HIGH seviyelerine ayırma.
- Eşik değerini aşan süreçleri tespit etme.
- Süreçleri CPU kullanım oranına göre büyükten küçüğe sıralama.
- Sonuçları JSON formatında raporlama.
- Rapor oluşturulma tarihini ve saatini kaydetme.
- Hata kontrolü ve hata yakalama mekanizması.

## CPU Eşik ve Severity Sistemi

Projede varsayılan CPU eşik değeri %50 olarak belirlenmiştir.

| CPU Kullanımı | Severity | Durum |
|---|---|---|
| %50 ve altı | LOW | NORMAL |
| %50 üzeri, %80 altı | MEDIUM | ESIK_ASILDI |
| %80 ve üzeri | HIGH | ESIK_ASILDI |

RAM kullanımı da ölçülerek rapora eklenmektedir. Severity değerlendirmesi CPU kullanımına göre yapılmaktadır.

## Kullanılan Python Kütüphaneleri

**json:** Analiz sonuçlarını JSON formatında kaydetmek için kullanılır.

**subprocess:** Linux komutlarını Python içerisinden çalıştırmak için kullanılır.

**datetime:** Raporun oluşturulma tarihini ve saatini almak için kullanılır.

## Kurulum ve Çalıştırma

Projenin çalışması için Python 3 yüklü bir Linux işletim sistemi gereklidir.

Projeyi bilgisayarınıza indirdikten sonra terminal üzerinden proje klasörüne girin.

Programı aşağıdaki komutla çalıştırın:

```bash
python3 250401062_24.py
```

## Çıktı

Program çalıştırıldığında analiz sonuçları `rapor.json` isimli dosyaya kaydedilir.

JSON raporunda aşağıdaki bilgiler bulunur:

- Analiz tarihi
- CPU eşik değeri
- Toplam süreç sayısı
- Uyarı sayısı
- Süreçlerin PID bilgileri
- Kullanıcı bilgileri
- CPU ve RAM kullanım oranları
- Çalışan komutlar
- Eşik aşımı durumu
- Severity seviyesi
- Önerilen işlemler

## Geliştirici

**Efe Ülger**

Bilişim Güvenliği Teknolojisi

OSTİM Teknik Üniversitesi

---

*Bu proje, Linux sistem süreçlerinin izlenmesi, kaynak kullanımının analiz edilmesi ve temel sistem performans değerlendirmesi amacıyla geliştirilmiştir.*
