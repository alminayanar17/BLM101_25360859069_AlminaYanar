# --- 1. ASCII TABLOSU / DONUSTURUCU FONKSIYONLAR ---

def karakter_bilgisi_satiri(karakter):
    # ord() fonksiyonu karakterin onluk (decimal) ASCII degerini verir.
    onluk = ord(karakter)    # format(onluk, "08b") sayiyi basinda sifir olacak sekilde 8 bit ikilik (binary) yapiya cevirir.
    ikilik = format(onluk, "08b")
    return f"'{karakter}' -> {onluk} -> {ikilik}"


def metin_ascii_tablosu(metin):
    # Girdi metindeki her karakter icin bilgi satirini uretip ekrana basar.
    print("\n--- ASCII Tablosu (Karakter -> Onluk -> Ikilik) ---")
    for kr in metin:
        print(karakter_bilgisi_satiri(kr))


# --- 2. SEZAR SIFRELEME VE COZME FONKSIYONLARI ---

def harf_kaydir(kr, anahtar):
    # Sadece buyuk (A-Z) ve kucuk (a-z) Ingilizce harfleri kaydirir.
    # Diger karakterlere (bosluk, noktalama, rakam vb.) dokunmadan geri dondurur.
    if "A" <= kr <= "Z":
        baslangic = ord("A")
        # 0..25 araligina cek, anahtari ekle, mod 26 al (Z'den sonra A'ya donsun), tekrar ASCII'ye cevir.
        yeni_kod = (ord(kr) - baslangic + anahtar) % 26 + baslangic
        return chr(yeni_kod)
    elif "a" <= kr <= "z":
        baslangic = ord("a")
        yeni_kod = (ord(kr) - baslangic + anahtar) % 26 + baslangic
        return chr(yeni_kod)
    else:
        return kr


def metin_sifrele(metin, anahtar):
    # Pozitif veya negatif girilen anahtari 0-25 araligina normalize eder.
    net_anahtar = anahtar % 26
    sifreli_harfler = []
    for kr in metin:
        sifreli_harfler.append(harf_kaydir(kr, net_anahtar))
    return "".join(sifreli_harfler)


def metin_coz(sifreli_metin, anahtar):
    # Sifrelemenin tam tersi: anahtari cikarmak icin -anahtar ile kaydiririz.
    return metin_sifrele(sifreli_metin, -anahtar)


# --- 3. KULLANICI MENUSU VE KONTROL AKISI ---

def tam_sayi_al(mesaj):
    # Kullanici hatali (harf vb.) anahtar girerse programin cokmesini engeller.
    while True:
        girdi = input(mesaj).strip()
        try:
            return int(girdi)
        except ValueError:
            print("Lutfen gecerli bir tam sayi giriniz (orn: 3).")


def menu_goster():
    print("\n=== ASCII Donusturucu ve Sezar Sifreleme/Cozme Konsolu ===")
    print("1 - Metnin ASCII Degerlerini Goster")
    print("2 - Metni Sifrele")
    print("3 - Sifreli Metni Coz")
    print("0 - Cikis")


def main():
    while True:
        menu_goster()
        secim = input("Seciminiz (1/2/3/0): ").strip()

        if secim == "1":
            metin = input("Metni giriniz: ")
            metin_ascii_tablosu(metin)

        elif secim == "2":
            metin = input("Sifrelenecek metni giriniz: ")
            anahtar = tam_sayi_al("Kaydirma anahtarini giriniz (orn: 3): ")
            sonuc = metin_sifrele(metin, anahtar)
            print(f"Sifreli Metin: {sonuc}")

        elif secim == "3":
            sifreli_metin = input("Cozulecek sifreli metni giriniz: ")
            anahtar = tam_sayi_al("Kaydirma anahtarini giriniz (orn: 3): ")
            sonuc = metin_coz(sifreli_metin, anahtar)
            print(f"Cozulmus Metin: {sonuc}")

        elif secim == "0":
            print("Programdan cikiliyor...")
            break

        else:
            print("Gecersiz secim! Lutfen 1, 2, 3 veya 0 giriniz.")


if __name__ == "__main__":
    main()
