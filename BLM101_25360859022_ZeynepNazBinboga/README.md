# BLM101 Bilgisayar Mühendisliğine Giriş - Dönem Projesi

## Öğrenci Bilgileri
- **Ad Soyad:** Zeynep Naz Binboğa
- **Öğrenci No:** 25360859022
- **Üniversite / Bölüm:** Bursa Teknik Üniversitesi - Bilgisayar Mühendisliği
- **Ders:** BLM101 Bilgisayar Mühendisliğine Giriş
- **Repo Adı:** `BLM101_25360859022_ZeynepNazBinboga`

---

## Proje Konusu
**3. Proje: Bilgisayar Mimarisi ve Bit Düzeyinde İşlemler (Bit Maskeleme Paneli)**  
*(Okul numarasının son hanesi 2 veya 7 olanlar için belirlenen konu)*

- **Kitap Kaynağı:** J. Glenn Brookshear & Dennis Brylow, *Bilgisayar Bilimine Giriş* — Chapter 2 (*2.1 Computer Architecture*, *2.2 Bitwise Operations: AND, OR, XOR*)

---

## Klasör Düzeni

```text
BLM101_25360859022_ZeynepNazBinboga/
├── src/
│   └── main.py        # Sanal Donanım Durum Paneli (Bit Maskeleme) kaynak kodu
├── sunum.pdf          # Konu anlatımı sunumu (26 sayfa)
└── README.md          # Proje açıklaması ve kullanım bilgileri
```

---

## Kurulum ve Çalıştırma

Program standart Python kütüphaneleri dışında ekstra bir paket gerektirmez. **Python 3** kurulu herhangi bir bilgisayarda doğrudan çalışır.

1. Terminal üzerinden proje klasörüne girin:
   ```bash
   cd BLM101_25360859022_ZeynepNazBinboga
   ```

2. Programı başlatın:
   ```bash
   python3 src/main.py
   ```
   *(Windows üzerinde `python src/main.py` komutu da kullanılabilir.)*

3. Açılan ekranda tüm donanımlar başlangıçta kapalı (`00000000`) olarak başlar ve menüden şu işlemleri yapabilirsiniz:
   - **1 (Durumları Gör):** 8-bitlik baytın ikilik, onluk, hexadecimal karşılıklarını ve açık olan donanımları listeler.
   - **2 (Bir Özelliği Aç):** Seçilen donanım bitini **Bitwise OR (`|`)** kullanarak `1` yapar.
   - **3 (Bir Özelliği Kapat):** Seçilen donanım bitini **Bitwise AND (`&`) ve NOT (`~`)** maskelemesi ile `0` yapar.
   - **4 (Bir Özelliği Tersine Çevir):** Seçilen donanım bitini **Bitwise XOR (`^`)** ile açık ise kapatır, kapalı ise açar.
   - **5 (Çıkış):** Programı sonlandırır.

---

## Proje ve Algoritma Açıklaması

Bu projede 8 farklı donanım özelliğinin açık/kapalı durumu ayrı ayrı 8 değişken yerine **tek bir 8-bitlik tamsayı (`durum_bayti`)** içinde bayrak (flag / status register) mantığıyla saklanmaktadır. Böylece bellekten tasarruf edilir ve donanım kontrolü doğrudan bit düzeyinde (bitwise) işlemlerle gerçekleştirilir.

### Donanım Bit Haritası (8-Bit Bayrak Kaydı)

| Bit Konumu | İkilik Maske (`1 << bit`) | Onluk Değer | Donanım Özelliği |
| :---: | :---: | :---: | :--- |
| **Bit 0 (LSB)** | `00000001` | `1` | Güç (Power) |
| **Bit 1** | `00000010` | `2` | Wi-Fi |
| **Bit 2** | `00000100` | `4` | Bluetooth |
| **Bit 3** | `00001000` | `8` | Kamera |
| **Bit 4** | `00010000` | `16` | Mikrofon |
| **Bit 5** | `00100000` | `32` | Konum (GPS) |
| **Bit 6** | `01000000` | `64` | Bildirim LED |
| **Bit 7 (MSB)** | `10000000` | `128` | Tasarruf Modu |

### Kullanılan Bitwise (Bit Düzeyinde) İşlemler

| İşlem | Operatör | Formül | Ne İşe Yarar? |
| :--- | :---: | :--- | :--- |
| **Maske Üretme** | `<<` | `maske = 1 << bit_no` | İlgili bit konumunda `1`, diğer yerlerde `0` bulunan maske üretir. |
| **Durum Okuma** | `&` | `(durum_bayti & maske) != 0` | İlgili bitin `1` (açık) olup olmadığını kontrol eder. |
| **Özellik Açma** | `\|` | `durum_bayti \| maske` | Diğer bitlere dokunmadan yalnızca seçilen biti `1` yapar. |
| **Özellik Kapatma** | `&` ve `~` | `durum_bayti & (~maske)` | Ters maske ile yalnızca seçilen biti `0` yapar, diğerlerini korur. |
| **Tersine Çevirme** | `^` | `durum_bayti ^ maske` | Seçilen bit `1` ise `0`, `0` ise `1` yapar (toggle). |

### Koddaki Fonksiyonlar

- `ikilik_metin(sayi)`: Verilen tamsayıyı `format(sayi & 0xFF, "08b")` kullanarak her zaman 8 haneli ikilik (`00000000`–`11111111`) metne dönüştürür.
- `bit_acik_mi(durum_bayti, bit_no)`: `1 << bit_no` maskesi ve `&` operatörüyle belirtilen bitin `1` olup olmadığını `True` / `False` olarak döndürür.
- `ozellik_ac(durum_bayti, bit_no)`: Bitwise OR (`|`) ile ilgili biti `1` yapar ve uygulanan maske işlemini ekranda gösterir.
- `ozellik_kapat(durum_bayti, bit_no)`: Bitwise AND (`&`) ve NOT (`~`) maskelemesiyle ilgili biti `0` yapar ve uygulanan ters maske işlemini gösterir.
- `ozellik_tersine_cevir(durum_bayti, bit_no)`: Bitwise XOR (`^`) ile ilgili bitin mevcut durumunu tersine çevirir.
- `durum_paneli_yazdir(durum_bayti)`: Güncel bayt değerini hem 8-bit kutucuklar (`[ 7 ] ... [ 0 ]`) hem de donanım durum tablosu halinde ekrana basar.
- `ozellik_sec()`: Kullanıcıdan `0` ile `7` arasında geçerli bir özellik numarası alır; hatalı girişlerde uyarı verip tekrar ister.
- `menu_goster()`: 5 maddelik ana işlem menüsünü yazdırır.
- `panel_calistir()`: `durum_bayti = 0` (`00000000`) başlangıç değeriyle ana `while` döngüsünü yönetir.

### Bit Maskeleme Akışı

```text
  [Başlangıç]     durum_bayti = 0  (00000000) -> Tüm donanımlar kapalı
       |
       v
  [Maske Üret]    maske = 1 << bit_no (Örn: Bluetooth için bit_no = 2 -> 00000100)
       |
       +---> Seçenek 2 (Aç)       : durum_bayti | maske
       +---> Seçenek 3 (Kapat)    : durum_bayti & (~maske)
       +---> Seçenek 4 (Tersle)   : durum_bayti ^ maske
       |
       v
  [Panel Çıktısı] Güncel 8-bit kutucuklar ve donanım tablosu ekrana yazdırılır
```

### Örnek Çalışma Senaryosu

Başlangıçta `durum_bayti = 00000000` iken sırasıyla şu işlemler yapıldığında baytın adım adım değişimi:

| Adım | Seçilen İşlem | Donanım (Bit) | Maske | İşlem | Yeni Bayt (İkilik) | Onluk |
| :---: | :--- | :--- | :---: | :--- | :---: | :---: |
| Başlangıç | - | - | - | Başlangıç durumu | `00000000` | `0` |
| 1. Adım | **2 - Aç** (`\|`) | Güç (`Bit 0`) | `00000001` | `00000000 \| 00000001` | `00000001` | `1` |
| 2. Adım | **2 - Aç** (`\|`) | Bluetooth (`Bit 2`) | `00000100` | `00000001 \| 00000100` | `00000101` | `5` |
| 3. Adım | **4 - Tersine Çevir** (`^`) | Wi-Fi (`Bit 1`) | `00000010` | `00000101 ^ 00000010` | `00000111` | `7` |
| 4. Adım | **3 - Kapat** (`& ~`) | Güç (`Bit 0`) | `~00000001` (`11111110`) | `00000111 & 11111110` | `00000110` | `6` |
| 5. Adım | **4 - Tersine Çevir** (`^`) | Bluetooth (`Bit 2`) | `00000100` | `00000110 ^ 00000100` | `00000010` | `2` |

*Sonuç olarak tek bir bayt olan `00000010` (`2`), yalnızca `Wi-Fi` (`Bit 1`) donanımının açık olduğunu gösterir.*

---

## Sunum Dosyası
- `sunum.pdf`: Bilgisayar mimarisi, ALU mantıksal işlemleri, bit düzeyinde işlemler (AND, OR, XOR, NOT, Shift), bayrak yazmaçları (Flags / Status Register), bit maskeleme tekniği ve `src/main.py` kodunun çalışma mantığını anlatan 26 sayfalık sunum dosyasıdır.
