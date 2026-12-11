# BLM101 Bilgisayar Mühendisliğine Giriş - Dönem Projesi
# Ad Soyad: Zeynep Naz Binboğa - Öğrenci No: 25360859022
# Proje 3: Bilgisayar Mimarisi ve Bit Düzeyinde İşlemler (Sanal Donanım Durum Paneli)


# 8 farklı cihaz özelliğini bit sırasına göre (0'dan 7'ye) tanımlayan liste
DONANIMLAR = [
    "Güç (Power)",      # Bit 0 (En sağdaki bit, değer: 1)
    "Wi-Fi",            # Bit 1 (değer: 2)
    "Bluetooth",        # Bit 2 (değer: 4)
    "Kamera",           # Bit 3 (değer: 8)
    "Mikrofon",         # Bit 4 (değer: 16)
    "Konum (GPS)",      # Bit 5 (değer: 32)
    "Bildirim LED",     # Bit 6 (değer: 64)
    "Tasarruf Modu",    # Bit 7 (En soldaki bit, değer: 128)
]


# 1. YARDIMCI DÖNÜŞÜM VE KONTROL FONKSİYONLARI

# Bu fonksiyon verilen tamsayıyı her zaman 8 haneli ikilik (binary) metne çevirir.
def ikilik_metin(sayi):
    # '& 0xFF' işlemi negatif veya 8 biti aşan değerlerde yalnızca alt 8 biti gösterir
    return format(sayi & 0xFF, "08b")


# Bu fonksiyon bitwise AND (&) ve sola kaydırma (<<) kullanarak ilgili bitin 1 olup olmadığını kontrol eder.
def bit_acik_mi(durum_bayti, bit_no):
    maske = 1 << bit_no
    return (durum_bayti & maske) != 0


# 2. BİT DÜZEYİNDE İŞLEM (BITWISE & MASKING) FONKSİYONLARI

# Bu fonksiyon bitwise OR (|) kullanarak belirtilen donanım bitini 1 yapar (özelliği açar).
def ozellik_ac(durum_bayti, bit_no):
    maske = 1 << bit_no
    yeni_durum = durum_bayti | maske
    print(f"\n[İşlem] {DONANIMLAR[bit_no]} açıldı (Bit {bit_no} -> 1).")
    print(f"  Maske (1 << {bit_no}) : {ikilik_metin(maske)}")
    print(f"  İşlem (OR |)     : {ikilik_metin(durum_bayti)} | {ikilik_metin(maske)} = {ikilik_metin(yeni_durum)}")
    return yeni_durum


# Bu fonksiyon bitwise AND (&) ve NOT (~) maskelemesi ile belirtilen biti 0 yapar (özelliği kapatır).
def ozellik_kapat(durum_bayti, bit_no):
    maske = 1 << bit_no
    ters_maske = ~maske
    yeni_durum = durum_bayti & ters_maske
    print(f"\n[İşlem] {DONANIMLAR[bit_no]} kapatıldı (Bit {bit_no} -> 0).")
    print(f"  Maske (1 << {bit_no})      : {ikilik_metin(maske)}")
    print(f"  Ters Maske (~maske) : {ikilik_metin(ters_maske)}")
    print(f"  İşlem (AND & NOT ~) : {ikilik_metin(durum_bayti)} & {ikilik_metin(ters_maske)} = {ikilik_metin(yeni_durum)}")
    return yeni_durum


# Bu fonksiyon bitwise XOR (^) kullanarak belirtilen biti tersine çevirir (açıksa kapatır, kapalıysa açar).
def ozellik_tersine_cevir(durum_bayti, bit_no):
    maske = 1 << bit_no
    yeni_durum = durum_bayti ^ maske
    yeni_yazi = "AÇIK" if bit_acik_mi(yeni_durum, bit_no) else "KAPALI"
    print(f"\n[İşlem] {DONANIMLAR[bit_no]} tersine çevrildi (Yeni durum: {yeni_yazi}).")
    print(f"  Maske (1 << {bit_no}) : {ikilik_metin(maske)}")
    print(f"  İşlem (XOR ^)    : {ikilik_metin(durum_bayti)} ^ {ikilik_metin(maske)} = {ikilik_metin(yeni_durum)}")
    return yeni_durum


# 3. EKRAN ÇIKTISI VE TABLO GÖSTERİM FONKSİYONLARI

# Bu fonksiyon güncel 8-bitlik durumu kutucuklar ve donanım tablosu halinde ekrana basar.
def durum_paneli_yazdir(durum_bayti):
    ikilik = ikilik_metin(durum_bayti)

    print("\n" + "=" * 56)
    print("           SANAL DONANIM DURUM PANELİ (8-BİT)")
    print("=" * 56)
    print(f"Bayt Değeri -> İkilik: {ikilik} | Onluk: {durum_bayti} | Hex: 0x{durum_bayti:02X}")

    # 8 bitin her birini soldan sağa (Bit 7 -> Bit 0) kutucuklar halinde çiziyoruz
    print("\nBit Konumları ve Değerleri (MSB -> LSB):")
    print("  Bit No : " + " ".join(f"[ {i} ]" for i in range(7, -1, -1)))
    print("  Değer  : " + " ".join(f"[ {ikilik[7 - i]} ]" for i in range(7, -1, -1)))

    # Her donanımın bit numarasını, maskesini ve güncel durumunu tablo olarak yazdırıyoruz
    print("\n+--------+------------------+------------+----------+")
    print("| Bit No | Donanım Özelliği | Maske      | Durum    |")
    print("+--------+------------------+------------+----------+")

    acik_listesi = []
    for bit_no in range(8):
        ad = DONANIMLAR[bit_no]
        maske_yazi = ikilik_metin(1 << bit_no)
        if bit_acik_mi(durum_bayti, bit_no):
            durum_yazi = "AÇIK (1)"
            acik_listesi.append(ad)
        else:
            durum_yazi = "KAPALI"
        print(f"|   {bit_no}    | {ad:<16} | {maske_yazi}   | {durum_yazi:<8} |")

    print("+--------+------------------+------------+----------+")

    if len(acik_listesi) == 0:
        print("Açık Donanımlar: Yok (Tüm özellikler kapalı)")
    else:
        print("Açık Donanımlar: " + ", ".join(acik_listesi))


# 4. KULLANICI GİRİŞİ VE MENÜ FONKSİYONLARI

# Bu fonksiyon kullanıcıdan 0-7 aralığında geçerli bir donanım bit numarası alır.
def ozellik_sec():
    print("\nDonanım Listesi:")
    for bit_no in range(8):
        print(f"  {bit_no} - {DONANIMLAR[bit_no]}")

    while True:
        giris = input("\nİşlem yapılacak özellik numarasını giriniz (0-7): ").strip()
        if giris.isdigit():
            bit_no = int(giris)
            if 0 <= bit_no <= 7:
                return bit_no
        print("Hatalı giriş! Lütfen 0 ile 7 arasında bir rakam giriniz.")


# Bu fonksiyon kullanıcıya ana işlem menüsünü ekranda gösterir.
def menu_goster():
    print("\n--- İŞLEM MENÜSÜ ---")
    print("1 - Durumları Gör (Bayt ve açık donanımlar)")
    print("2 - Bir Özelliği Aç (Bitwise OR |)")
    print("3 - Bir Özelliği Kapat (Bitwise AND & ve NOT ~)")
    print("4 - Bir Özelliği Tersine Çevir (Bitwise XOR ^)")
    print("5 - Çıkış")


# Bu fonksiyon başlangıçta tüm özellikleri kapalı (00000000) kabul ederek simülatörü çalıştırır.
def panel_calistir():
    # Başlangıçta tüm donanım bayrakları kapalıdır (8 bit = 00000000)
    durum_bayti = 0

    print("SANAL DONANIM DURUM PANELİNE HOŞ GELDİNİZ")
    print("Başlangıç durumu tüm özellikler kapalı (00000000) olarak ayarlandı.")
    durum_paneli_yazdir(durum_bayti)

    while True:
        menu_goster()
        secim = input("\nSeçiminiz (1-5): ").strip()

        if secim == "1":
            durum_paneli_yazdir(durum_bayti)

        elif secim == "2":
            bit_no = ozellik_sec()
            durum_bayti = ozellik_ac(durum_bayti, bit_no)
            durum_paneli_yazdir(durum_bayti)

        elif secim == "3":
            bit_no = ozellik_sec()
            durum_bayti = ozellik_kapat(durum_bayti, bit_no)
            durum_paneli_yazdir(durum_bayti)

        elif secim == "4":
            bit_no = ozellik_sec()
            durum_bayti = ozellik_tersine_cevir(durum_bayti, bit_no)
            durum_paneli_yazdir(durum_bayti)

        elif secim == "5":
            print("\nProgramdan çıkılıyor. Son bayt durumu:", ikilik_metin(durum_bayti))
            break

        else:
            print("Geçersiz seçim! Lütfen 1 ile 5 arasında bir değer giriniz.")


# PROGRAMIN BAŞLANGIÇ NOKTASI

if __name__ == "__main__":
    panel_calistir()
