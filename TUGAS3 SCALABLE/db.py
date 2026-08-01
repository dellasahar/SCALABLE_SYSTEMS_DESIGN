import sqlite3
import random
from datetime import datetime, timedelta

# Membuat koneksi ke database
conn = sqlite3.connect('bank_data.db')
cursor = conn.cursor()

# Membuat tabel transaksi
cursor.execute('''
    CREATE TABLE IF NOT EXISTS transaksi (
        trx_id TEXT PRIMARY KEY,
        no_rekening TEXT,
        tipe_transaksi TEXT,
        nominal REAL,
        tanggal TEXT,
        status TEXT,
        keterangan TEXT
    )
''')

print("Sedang menanamkan 50.000 data transaksi ke SQLite disk...")

tipe_opsi = ['PAYMENT', 'TRANSFER', 'WITHDRAWAL', 'DEPOSIT']
status_opsi = ['SUCCESS', 'PENDING', 'FAILED']

data_bulk = []
for i in range(1, 50001):
    trx_id = f"TRX-100000-{i:05d}"
    no_rekening = f"10584-{random.randint(111111, 999999)}"
    tipe = random.choice(tipe_opsi)
    nominal = round(random.uniform(10000, 5000000), 2)
    tanggal = (datetime.now() - timedelta(days=random.randint(0, 30))).strftime('%Y-%m-%d %H:%M:%S')
    status = random.choice(status_opsi)
    keterangan = f"Transaksi simulasi indeks ke-{i}"
    
    data_bulk.append((trx_id, no_rekening, tipe, nominal, tanggal, status, keterangan))

# Memasukkan data secara bertahap (bulk insert)
cursor.executemany('INSERT OR REPLACE INTO transaksi VALUES (?,?,?,?,?,?,?)', data_bulk)
conn.commit()
conn.close()

print("Injeksi basis data selesai! File bank_data.db berhasil dibuat.")