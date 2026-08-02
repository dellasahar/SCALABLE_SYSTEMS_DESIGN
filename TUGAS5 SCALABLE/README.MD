# Analisis dan Simulasi Cluster Replikasi Database Master-Slave

## Deskripsi

Proyek ini merupakan simulasi **Cluster Replikasi Database Master-Slave** pada arsitektur sistem terdistribusi yang dikembangkan menggunakan **Python**. Aplikasi ini bertujuan untuk membantu memahami konsep replikasi database, mekanisme failover, serta perbedaan karakteristik replikasi sinkron (Synchronous Replication) dan asinkron (Asynchronous Replication).

Melalui dashboard interaktif, pengguna dapat melakukan simulasi penulisan data, mengatur latensi jaringan, menguji proses replikasi, serta mensimulasikan kegagalan (crash) pada node Master untuk mengamati perilaku sistem.

---

## Tujuan Proyek

- Memahami konsep replikasi database pada sistem terdistribusi.
- Menganalisis perbedaan replikasi sinkron dan asinkron.
- Mengamati pengaruh latensi jaringan terhadap waktu respons transaksi.
- Mensimulasikan mekanisme failover ketika Master mengalami kegagalan.
- Menjadi media pembelajaran pada mata kuliah **Scalable Systems Design**.

---

## Fitur

- Dashboard berbasis web.
- Simulasi arsitektur **1 Master dan 2 Slave**.
- Mode replikasi **Asynchronous**.
- Mode replikasi **Synchronous**.
- Pengaturan simulasi latensi jaringan.
- Simulasi **Master Crash / Failover**.
- Reset database.
- Monitoring status node secara real-time.
- Log aktivitas sistem.

---

## Arsitektur Sistem

```
                Client
                   │
                   ▼
        Dashboard Replikasi Database
                   │
        ┌──────────┴──────────┐
        │                     │
        ▼                     ▼
   Master Node          Log Aktivitas
   (Read / Write)
        │
   ┌────┴────┐
   ▼         ▼
Slave 1    Slave 2
(Read)     (Read)
```

---

## Teknologi yang Digunakan

- Python 3.10+
- HTTP Server
- SocketServer
- HTML5
- CSS (Tailwind CSS)
- JavaScript
- JSON

---

## Struktur Folder

```
project/
│
├── app.py
├── README.md
└── LAPORAN MASTER-SLAVE.pdf
```

---

## Cara Menjalankan Program

1. Pastikan Python telah terinstal.

2. Clone repository.

```bash
git clone https://github.com/username/master-slave-replication.git
```

3. Masuk ke folder proyek.

```bash
cd master-slave-replication
```

4. Jalankan aplikasi.

```bash
python app.py
```

5. Buka browser.

```
http://localhost:8501
```

---

## Cara Penggunaan

1. Pilih mode replikasi (**Asynchronous** atau **Synchronous**).
2. Tentukan nilai latensi jaringan.
3. Masukkan ID transaksi dan nama item.
4. Klik **Kirim Write Operation**.
5. Amati proses replikasi pada Master dan Slave.
6. Gunakan tombol **Simulasi Crash / Failover** untuk menguji ketahanan sistem.
7. Gunakan tombol **Reset Database** untuk mengembalikan kondisi awal.

---

## Mode Replikasi

### Asynchronous Replication

- Master langsung memberikan respons kepada klien.
- Replikasi ke Slave dilakukan setelah transaksi berhasil.
- Waktu respons lebih cepat.
- Menggunakan konsep **Eventual Consistency**.

### Synchronous Replication

- Master menunggu seluruh Slave menerima data.
- Menjamin **Strong Consistency**.
- Waktu respons bergantung pada latensi jaringan.

---

## Hasil Pengujian

### Replikasi Asinkron

- Respons transaksi sangat cepat.
- Tidak terpengaruh secara langsung oleh latensi jaringan.
- Cocok untuk aplikasi yang mengutamakan ketersediaan.

### Replikasi Sinkron

- Menjamin konsistensi data.
- Waktu respons lebih lama karena menunggu seluruh Slave.

### Simulasi Failover

- Ketika Master mengalami crash, operasi penulisan dihentikan.
- Node Slave tetap dapat digunakan untuk operasi pembacaan.

---

## Konsep yang Dipelajari

- Distributed Systems
- Database Replication
- Master-Slave Architecture
- High Availability
- Failover
- Network Latency
- Strong Consistency
- Eventual Consistency

---

## Pengembangan Selanjutnya

Beberapa pengembangan yang dapat dilakukan pada proyek ini antara lain:

- Implementasi algoritma konsensus (Raft atau Paxos).
- Integrasi dengan database nyata seperti PostgreSQL atau MySQL.
- Simulasi network partition.
- Penambahan monitoring performa secara real-time.
- Implementasi multi-master replication.

---

## Penulis

**Nama :** Dela Sahar

**NIM :** 105841119423

**Program Studi :** Informatika

**Fakultas :** Teknik

**Universitas :** Universitas Muhammadiyah Makassar

**Mata Kuliah :** Scalable Systems Design

**Dosen Pengampu :** Runal Rezkiawan, S.Kom., M.T.

---

## Lisensi

Proyek ini dibuat untuk keperluan akademik sebagai tugas mata kuliah **Scalable Systems Design**. Silakan digunakan sebagai referensi pembelajaran dengan tetap mencantumkan sumber apabila dikembangkan lebih lanjut.