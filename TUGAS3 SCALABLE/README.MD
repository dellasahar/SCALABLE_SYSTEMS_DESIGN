# TUGAS 3 - Analisis Performa dan Skalabilitas Sistem Verifikasi Transaksi Menggunakan In-Memory Caching

## Deskripsi

Proyek ini merupakan implementasi konsep **Scalable Systems** dengan membangun sistem verifikasi transaksi perbankan sederhana bernama **SafeBank Ku**.

Sistem memanfaatkan **SQLite** sebagai database utama dan menerapkan strategi **In-Memory Caching** (simulasi Redis) menggunakan pola **Cache-Aside** untuk meningkatkan performa akses data. Selain itu, antarmuka web menggunakan **Flask** dan **Tailwind CSS melalui CDN** agar aset statis dapat dimuat dengan lebih efisien. :contentReference[oaicite:1]{index=1}

---

## Tujuan

- Memahami konsep In-Memory Caching.
- Menerapkan pola Cache-Aside pada aplikasi web.
- Membandingkan performa Cache Miss dan Cache Hit.
- Menganalisis peningkatan kecepatan akses data menggunakan cache.

---

## Teknologi yang Digunakan

- Python
- Flask
- SQLite
- Simulasi Redis (In-Memory Cache)
- Tailwind CSS (CDN)

---

## Struktur Folder

```
TUGAS3 SCALABLE/
│── app.py
│── db.py
│── bank_data.db
│── TUGAS3_HASIL UJI COBA CACHE_DELA SAHAR.pdf
│── README.md
```

---

## Penjelasan File

### app.py
Program utama yang menjalankan aplikasi Flask.

Fitur utama:

- Dashboard verifikasi transaksi.
- Implementasi Cache-Aside.
- Simulasi Redis menggunakan dictionary Python.
- TTL (Time-To-Live) selama 60 detik.
- Menampilkan status Cache Hit dan Cache Miss.
- Mengukur waktu respons sistem. :contentReference[oaicite:2]{index=2} :contentReference[oaicite:3]{index=3}

### db.py

Digunakan untuk membuat database SQLite dan menghasilkan **50.000 data transaksi simulasi** secara otomatis. :contentReference[oaicite:4]{index=4}

### bank_data.db

Database SQLite yang menyimpan seluruh data transaksi simulasi.

### Laporan PDF

Berisi penjelasan teori, implementasi, pengujian, analisis performa, dan kesimpulan proyek. :contentReference[oaicite:5]{index=5}

---

## Cara Menjalankan Program

### 1. Install Flask

```bash
pip install flask
```

### 2. Membuat Database

```bash
python db.py
```

### 3. Menjalankan Aplikasi

```bash
python app.py
```

### 4. Membuka Browser

```
http://127.0.0.1:5000
```

---

## Cara Pengujian

1. Jalankan aplikasi.
2. Masukkan ID transaksi, misalnya:

```
TRX-100000-00001
```

3. Pencarian pertama akan menghasilkan **Cache Miss** karena data masih diambil dari SQLite.

4. Lakukan pencarian kembali dengan ID yang sama.

5. Sistem akan menampilkan **Cache Hit** karena data sudah tersimpan pada cache sehingga waktu respons menjadi jauh lebih cepat. :contentReference[oaicite:6]{index=6} :contentReference[oaicite:7]{index=7}

---

## Hasil Pengujian

Hasil pengujian menunjukkan bahwa penggunaan In-Memory Caching mampu meningkatkan performa sistem secara signifikan.

- Cache Miss → Data diambil dari SQLite sehingga waktu respons lebih lama.
- Cache Hit → Data diambil dari memori (cache) sehingga proses berlangsung jauh lebih cepat.

Penggunaan caching berhasil mengurangi latensi dan meningkatkan efisiensi akses data pada sistem verifikasi transaksi. :contentReference[oaicite:8]{index=8}

---

## Kesimpulan

Implementasi strategi In-Memory Caching dengan pola Cache-Aside berhasil meningkatkan performa sistem verifikasi transaksi. Data yang telah tersimpan di cache dapat diakses jauh lebih cepat dibandingkan pengambilan langsung dari database, sehingga beban database berkurang dan respons aplikasi menjadi lebih optimal. :contentReference[oaicite:9]{index=9}

---

## Author

**Nama:** Dela Sahar

**NIM:** 105841119423

**Mata Kuliah:** Scalable Systems Design

**Program Studi:** Informatika

**Universitas Muhammadiyah Makassar**