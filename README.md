# BLM101_25360859069_AlminaYanar
# ASCII Dönüştürücü ve Sezar Şifreleme/Çözme Konsolu

## Öğrenci Bilgileri
* **Ad Soyad:** Almina Yanar
* **Öğrenci Numarası:** 25360859069

## Proje Konusu
* **Grup:** 5. Grup: Karakter Temsili ve Metin Gizleme (ASCII & Sezar)

## Kurulum ve Çalıştırma

### Gereksinimler
* **Python Sürümü:** Python 3.14.7 (Python 3 serisi ile uyumludur; ek kütüphane kurmaya gerek yoktur).

### Çalıştırma Adımları
1. **Dosyaları Manuel İndirin:** GitHub depo sayfasında **Code > Download ZIP** seçeneğine tıklayarak proje dosyalarını bilgisayarınıza indirin ve sıkıştırılmış klasörü sağ tıklayıp **Buraya Ayıkla / Extract All** ile bir klasöre çıkarın.
2. **Klasörü Açın:** Çıkarılan proje klasörünü açın (`main.py` dosyasının bu klasörde olduğundan emin olun).
3. **Programı Çalıştırın:**
   * **Editör / IDE ile:** `main.py` dosyasını VS Code, PyCharm veya IDLE gibi bir programda açıp **Run** butonuna basın.
   * **Terminal / Komut İstemi ile:** Klasör içinde terminal veya CMD/PowerShell açıp işletim sisteminize göre şu komutu girin:
     * **macOS / Linux:** `python3 main.py`
     * **Windows:** `python main.py`

## Proje ve Algoritma Açıklaması

### Kodun Mimarisi
Program tek bir karmaşık blok yerine, her biri belirli bir görevi üstlenen küçük fonksiyonlara bölünerek modüler bir yapıda kurulmuştur. İşlemler **ASCII dönüşümü** (`karakter_bilgisi_satiri`, `metin_ascii_tablosu`), **Sezar şifreleme/çözme** (`harf_kaydir`, `metin_sifrele`, `metin_coz`) ve **kullanıcı arayüzü/giriş kontrolü** (`tam_sayi_al`, `menu_goster`, `main`) olmak üzere net şekilde ayrılmıştır.

### Fonksiyonların Amaçları
* **`karakter_bilgisi_satiri(karakter)`:** Tek bir karakterin onluk ASCII değerini ve 8 bitlik ikilik karşılığını tek satırlık çıktı formatına dönüştürür.
* **`metin_ascii_tablosu(metin)`:** Kullanıcının girdiği metindeki tüm karakterler için ASCII satırlarını üretip ekrana listeler.
* **`harf_kaydir(kr, anahtar)`:** Tek bir karakteri anahtara göre kaydırır; yalnızca harfleri işleyip boşluk ve noktalama işaretlerine dokunmaz.
* **`metin_sifrele(metin, anahtar)`:** Verilen metni kaydırma anahtarına göre şifreleyip tek bir metin olarak döndürür.
* **`metin_coz(sifreli_metin, anahtar)`:** Şifrelenmiş metni aynı anahtarı kullanarak orijinal metne geri çevirir.
* **`tam_sayi_al(mesaj)`:** Kullanıcıdan geçerli bir tam sayı anahtar alınmasını sağlar ve hatalı girişlerde programın çökmesini önler.
* **`menu_goster()` ve `main()`:** Kullanıcı menüsünü ekrana getirir ve seçime göre ilgili fonksiyonları çalıştırır.

### Çalışma Mantığı
* **ASCII ve İkilik Dönüşüm:** `ord()` karakterin sayısal ASCII kodunu verir, `format(deger, "08b")` ise bu sayıyı başında sıfır olacak şekilde 8 bitlik ikilik (`binary`) gösterime çevirir (örneğin `'A' -> 65 -> 01000001`).
* **Harf Kaydırma ve Modüler Aritmetik (`% 26`):** Büyük (`A-Z`) ve küçük (`a-z`) harfler kendi başlangıç ASCII kodları (`ord("A")` veya `ord("a")`) çıkarılarak `0-25` aralığına alınır. Kaydırma anahtarı eklendikten sonra `'Z'`'den sonra `'A'`'ya dönebilmek ve büyük/negatif anahtarları sınırda tutmak için `% 26` uygulanır, ardından `chr()` ile harfe geri çevrilir.
* **Harf Dışı Karakterlerin Korunması:** Boşluk, noktalama işaretleri veya `A-Z` / `a-z` dışındaki karakterler kaydırmaya girmeden olduğu gibi korunur.
* **Çözme İşlemi:** Şifrelemede ileri yönde kaydırılan harfleri geri almak için `metin_coz` fonksiyonu `metin_sifrele(sifreli_metin, -anahtar)` çağrısıyla ters yönde kaydırma yapar.
