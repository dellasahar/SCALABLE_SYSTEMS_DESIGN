# 🌐 Simulasi Teorema CAP (Consistency, Availability, Partition Tolerance)

## 📖 Deskripsi

Proyek ini merupakan implementasi simulasi **Teorema CAP (Consistency, Availability, Partition Tolerance)** pada sistem terdistribusi menggunakan bahasa pemrograman **Python**.

Aplikasi ini dibuat sebagai media pembelajaran untuk memahami trade-off antara **Consistency (C)**, **Availability (A)**, dan **Partition Tolerance (P)** ketika terjadi gangguan jaringan (*network partition*) pada sistem terdistribusi.

Selain simulasi melalui terminal (CLI), proyek ini juga menyediakan:

- Dashboard interaktif berbasis **Streamlit**
- Generator presentasi otomatis menggunakan **python-pptx**

---

# ✨ Fitur

- Simulasi Cluster 3 Node
- Mode **CP (Consistency + Partition Tolerance)**
- Mode **AP (Availability + Partition Tolerance)**
- Simulasi Network Partition
- Dashboard Web Interaktif menggunakan Streamlit
- Generator Slide Presentasi Otomatis
- Visualisasi Latency
- Simulasi Write Transaction
- Perbandingan Perilaku CP vs AP

---

# 📁 Struktur Folder

```
CAP-Theorem-Simulation/
│
├── app.py
├── cap_simulation.py
├── generate_cap_theorem_slides.py
├── README.md
└── TUGAS4_HASIL UJI COBA Teorema CAP.pdf
```

---

# 🛠️ Teknologi yang Digunakan

- Python 3.x
- Streamlit
- python-pptx
- Time Module

---

# 📦 Instalasi

Clone repository

```bash
git clone https://github.com/username/cap-theorem-simulation.git
```

Masuk ke folder proyek

```bash
cd cap-theorem-simulation
```

Install seluruh dependency

```bash
pip install streamlit python-pptx
```

---

# ▶️ Menjalankan Dashboard

Jalankan aplikasi Streamlit

```bash
streamlit run app.py
```

Dashboard akan berjalan pada browser

```
http://localhost:8501
```

---

# ▶️ Menjalankan Simulasi CLI

```bash
python cap_simulation.py
```

Program akan mensimulasikan perilaku cluster saat:

- Kondisi Normal
- Terjadi Network Partition
- Mode CP
- Mode AP

---

# ▶️ Membuat Slide Presentasi

```bash
python generate_cap_theorem_slides.py
```

Output:

```
CAP_Theorem_Presentation.pptx
```

---

# ⚙️ Cara Kerja

## Mode CP

Pada mode ini sistem akan:

- Memprioritaskan Consistency
- Menolak transaksi ketika terdapat node yang terisolasi
- Menghindari inkonsistensi data

Contoh:

```
WRITE REJECTED

Node C Partitioned

Consistency First
```

---

## Mode AP

Pada mode ini sistem akan:

- Memprioritaskan Availability
- Tetap menerima transaksi
- Menyinkronkan data setelah jaringan kembali normal
- Menggunakan konsep Eventual Consistency

Contoh:

```
WRITE SUCCESS

Written to 2 Active Nodes
```

---

# 🖥️ Dashboard

Dashboard terdiri dari dua halaman utama.

## Dashboard Topologi

Digunakan untuk:

- Memilih Mode CAP
- Mengaktifkan atau menonaktifkan node
- Mensimulasikan Network Partition

---

## Eksekusi Transaksi

Digunakan untuk:

- Mengirim operasi Write
- Melihat hasil transaksi
- Melihat latency
- Membandingkan Mode CP dan AP

---

# 📊 Hasil Simulasi

## Kondisi Normal

- Semua node aktif
- Data berhasil direplikasi
- Konsistensi terjaga
- Availability tinggi

---

## Saat Network Partition

### Mode CP

- Write ditolak
- Latency meningkat
- Konsistensi tetap terjaga

### Mode AP

- Write berhasil
- Latency rendah
- Node yang terisolasi akan disinkronkan kemudian

---

# 🎯 Tujuan Proyek

- Memahami konsep Teorema CAP
- Mensimulasikan trade-off sistem terdistribusi
- Membandingkan arsitektur CP dan AP
- Menjadi media pembelajaran Scalable Systems Design

---

# 📚 Referensi

- Eric Brewer – CAP Theorem
- Gilbert & Lynch – Brewer's Conjecture
- Martin Kleppmann – Designing Data-Intensive Applications
- Distributed Systems – Tanenbaum
- Dokumentasi Streamlit
- Dokumentasi python-pptx

---

# 👩‍🎓 Informasi Akademik

**Mata Kuliah**

Scalable Systems Design

**Program Studi**

Informatika

**Fakultas**

Fakultas Teknik

**Universitas**

Universitas Muhammadiyah Makassar

---

# 👤 Penulis

**Nama:** Dela Sahar

**NIM:** 105841119423

---

# 📄 Lisensi

Proyek ini dibuat untuk keperluan akademik sebagai tugas mata kuliah **Scalable Systems Design**.