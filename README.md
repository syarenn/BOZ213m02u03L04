
# BOZ213m02u03L04: 3.4.8 LAB Haftanın günleri

## 1. Proje ne yapıyor?

Haftanın günlerini saklıyor, verilen gün sayısı kadar
ileri veya geri giderek yeni günü belirliyor.
Geçersiz bir gün adı verildiğinde hata oluşturuyor.

## 2. Proje neden faydalıdır?

Nesne tabanlı programlama, sınıflar, gizli özellikler,
mod alma işlemi ve özel hata yönetimi konularının
öğrenilmesini sağlar.

## 3. Projede hangi yapılar kullanılmıştır?

- class: Sınıf oluşturmak için kullanılır.
- self: Nesnenin kendi özelliklerine erişmesini sağlar.
- __init__(): Nesnenin başlangıç değerlerini belirler.
- __str__(): Nesnenin string olarak gösterilmesini sağlar.
- __days: Haftanın günlerini saklayan gizli sınıf özelliğidir.
- __day: Günün indeksini saklayan gizli nesne özelliğidir.
- index(): Elemanın listedeki indeksini bulur.
- not in: Bir değerin listede bulunmadığını kontrol eder.
- if: Belirtilen koşulu kontrol eder.
- %: Bölme işleminden kalan değeri hesaplar.
- add_days(): Belirtilen gün sayısı kadar ileri gider.
- subtract_days(): Belirtilen gün sayısı kadar geri gider.
- Exception: Özel hata sınıfı oluşturmak için kullanılır.
- WeekDayError: Geçersiz gün adları için oluşturulan hata sınıfıdır.
- raise: Belirtilen hatayı oluşturur.
- pass: Herhangi bir işlem yapmadan geçilmesini sağlar.
- try-except: Oluşabilecek hataları kontrol eder.
- return: Metodun sonucunu döndürür.
- print(): Sonucu ekrana yazdırır.

## 4. Proje nasıl çalışır?

Haftanın günleri bir liste içerisinde saklanır.
Girilen günün listede bulunup bulunmadığı kontrol edilir.

Geçerli bir gün girildiğinde index() metodu ile
günün listedeki konumu bulunur.

add_days() metodu gün sayısını artırırken
subtract_days() metodu gün sayısını azaltır.

Mod alma işlemi (%) sayesinde haftanın yedi günlük
döngüsü korunur.

Geçersiz bir gün adı girildiğinde WeekDayError
hatası oluşturulur ve try-except ile yakalanır.

## 5. Proje nasıl çalıştırılır?

Python ortamında kod çalıştırılır.
Kullanıcıdan herhangi bir veri alınmaz.

Beklenen çıktı:

Pzt
Sal
Paz
Üzgünüm sana bu şekilde hizmet edemem.

## 6. Kullanıcılar nereden yardım alabilir?

Python dokümantasyonundan ve ders materyallerinden
yardım alabilirler.

## 7. Projeyi kim geliştirdi?

Nesne Tabanlı Programlama dersi kapsamında
geliştirilmiştir.

## Lisans (License)

Bu proje MIT lisansı altında lisanslanmıştır.
