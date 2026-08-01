from flask import Flask, request, render_template_string
import sqlite3
import time
import random

app = Flask(__name__)

# Simulasi Redis RAM dan TTL Store
simulasi_redis_ram = {}
simulasi_ttl_store = {}
TTL_DURASI = 60  # Waktu kedaluwarsa cache (60 detik)

# Template HTML & Tailwind CSS (via CDN)
HTML_TEMPLATE = """
<!DOCTYPE html>
<html lang="id">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>SafeBank Ku - Banking</title>
    <!-- Integrasi CDN Tailwind CSS -->
    <script src="https://cdn.tailwindcss.com"></script>
</head>
<body class="bg-slate-100 min-h-screen font-sans flex flex-col items-center justify-center p-4">
    
    <div class="max-w-4xl w-full">
        <!-- Main Card Container Utama -->
        <div class="bg-white rounded-3xl shadow-xl border border-slate-100 p-8 sm:p-10 mb-6">
            
            <!-- Header dengan Ikon Bulat Keypad di Tengah (Menggunakan SVG Bawaan) -->
            <div class="text-center mb-8">
                <div class="inline-block relative mb-4">
                    <div class="w-24 h-24 rounded-full bg-slate-800 border-4 border-white shadow-md mx-auto flex items-center justify-center">
                        <!-- SVG Ikon Mesin Keypad/ATM -->
                        <svg class="w-12 h-12 text-blue-400" fill="none" stroke="currentColor" viewBox="0 0 24 24" xmlns="http://www.w3.org/2000/svg">
                            <path stroke-linecap="round" stroke-linejoin="round" stroke-width="1.5" d="M12 4v1m6 11h2m-6 0h-2v4m0-11v3m0 0h.01M12 12h.01M15 12h.01M12 15h.01M15 15h.01M12 18h.01M15 18h.01M9 6h6a2 2 0 012 2v10a2 2 0 01-2 2H9a2 2 0 01-2-2V8a2 2 0 012-2z"></path>
                        </svg>
                    </div>
                </div>
                <h1 class="text-3xl font-extrabold text-blue-900 tracking-tight">SafeBank Ku Banking</h1>
                <p class="text-xs sm:text-sm text-slate-500 mt-1 font-medium">
                    Sistem Analisis Skalabilitas Terintegrasi CDN & In-Memory Caching
                </p>
            </div>

            <div class="border-t border-slate-100 mb-8"></div>

            <!-- Form Pencarian -->
            <div class="bg-blue-50/80 p-5 sm:p-6 rounded-2xl border border-blue-100/80">
                <h2 class="text-xs font-bold text-blue-800 uppercase tracking-wider mb-3">
                    VERIFIKASI TRANSAKSI NASABAH (PENCARIAN DATA)
                </h2>
                <form action="/search" method="GET" class="flex flex-col sm:flex-row gap-3">
                    <input type="text" name="id" value="{{ trx_id if trx_id else '' }}" 
                           placeholder="Masukkan ID Transaksi (Contoh input: TRX-100000-00005 atau TRX-100000-00450)" 
                           class="flex-1 px-4 py-3 bg-white border border-slate-200 rounded-xl focus:outline-none focus:ring-2 focus:ring-blue-500 text-sm placeholder-slate-400" required>
                    <button type="submit" class="bg-blue-600 hover:bg-blue-700 text-white font-bold px-7 py-3 rounded-xl text-sm transition duration-200 shadow-md shadow-blue-500/20 whitespace-nowrap">
                        Periksa Sistem
                    </button>
                </form>
            </div>

        </div>

        {% if error_msg %}
        <div class="bg-red-50 border border-red-200 text-red-700 px-5 py-4 rounded-2xl mb-6 text-sm font-medium">
            {{ error_msg }}
        </div>
        {% endif %}

        {% if data %}
        <!-- Tampilan Hasil Pencarian -->
        <div class="grid grid-cols-1 md:grid-cols-3 gap-6">
            
            <!-- Detail Transaksi (Kiri) -->
            <div class="md:col-span-2 bg-white p-6 sm:p-8 rounded-3xl shadow-lg border border-slate-100">
                <div class="flex items-center gap-2.5 mb-6">
                    <span class="h-3 w-3 rounded-full bg-blue-600"></span>
                    <h2 class="text-lg font-bold text-slate-800">Detail Transaksi Rekaman Disk</h2>
                </div>

                <div class="grid grid-cols-2 gap-y-6 gap-x-4 text-sm">
                    <div>
                        <p class="text-xs text-slate-400 font-medium">ID Transaksi</p>
                        <p class="font-bold text-slate-800 mt-0.5">{{ data['trx_id'] }}</p>
                    </div>
                    <div>
                        <p class="text-xs text-slate-400 font-medium">Nomor Rekening</p>
                        <p class="font-bold text-slate-800 mt-0.5">{{ data['no_rekening'] }}</p>
                    </div>
                    <div>
                        <p class="text-xs text-slate-400 font-medium">Jenis Operasi</p>
                        <span class="inline-block px-2.5 py-1 bg-blue-50 text-blue-600 font-semibold text-xs rounded-md border border-blue-200/60 mt-1">
                            {{ data['tipe_transaksi'] }}
                        </span>
                    </div>
                    <div>
                        <p class="text-xs text-slate-400 font-medium">Nominal Transaksi</p>
                        <p class="font-bold text-emerald-600 text-base mt-0.5">Rp {{ "{:,.2f}".format(data['nominal']) }}</p>
                    </div>
                    <div>
                        <p class="text-xs text-slate-400 font-medium">Tanggal Eksekusi</p>
                        <p class="text-slate-700 font-medium mt-0.5">{{ data['tanggal'] }}</p>
                    </div>
                    <div>
                        <p class="text-xs text-slate-400 font-medium">Status Validasi</p>
                        {% if data['status'] == 'SUCCESS' %}
                            <span class="inline-block px-2.5 py-1 bg-green-100 text-green-700 font-bold text-xs rounded-md mt-1">SUCCESS</span>
                        {% elif data['status'] == 'PENDING' %}
                            <span class="inline-block px-2.5 py-1 bg-yellow-100 text-yellow-700 font-bold text-xs rounded-md mt-1">PENDING</span>
                        {% else %}
                            <span class="inline-block px-2.5 py-1 bg-red-100 text-red-700 font-bold text-xs rounded-md mt-1">FAILED</span>
                        {% endif %}
                    </div>
                </div>

                <div class="mt-8 pt-4 border-t border-slate-100 text-xs text-slate-400">
                    * {{ data['keterangan'] }}
                </div>
            </div>

            <!-- Card Analisis Performa Web (Kanan) -->
            <div class="bg-slate-900 text-white p-6 sm:p-8 rounded-3xl shadow-xl flex flex-col justify-between">
                <div>
                    <h3 class="text-base font-bold border-b border-slate-800 pb-3 mb-4">Analisis Performa Web</h3>
                    
                    <!-- Badge Status -->
                    <div class="text-center my-4">
                        {% if status == 'HIT' %}
                            <div class="border border-emerald-500/50 bg-emerald-500/10 text-emerald-400 font-extrabold py-2.5 px-4 rounded-xl tracking-wider text-sm">
                                STATUS: CACHE HIT
                            </div>
                        {% else %}
                            <div class="border border-slate-700 bg-slate-800 text-slate-200 font-extrabold py-2.5 px-4 rounded-xl tracking-wider text-sm">
                                STATUS: CACHE MISS
                            </div>
                        {% endif %}
                    </div>

                    <!-- Metrics -->
                    <div class="space-y-3.5 text-xs mt-6">
                        <div class="flex justify-between items-center">
                            <span class="text-slate-400">Waktu Respons:</span>
                            <span class="font-mono font-bold text-yellow-400 text-sm">{{ latency }} ms</span>
                        </div>
                        <div class="flex justify-between items-center">
                            <span class="text-slate-400">Media Pembacaan:</span>
                            {% if status == 'HIT' %}
                                <span class="text-blue-400 font-medium">In-Memory RAM</span>
                            {% else %}
                                <span class="text-slate-300 font-medium">SQLite Disk Storage</span>
                            {% endif %}
                        </div>
                        <div class="flex justify-between items-center">
                            <span class="text-slate-400">Sisa Umur Cache (TTL):</span>
                            <span class="text-slate-200 font-medium">{{ ttl_info }}</span>
                        </div>
                    </div>
                </div>

                <div class="mt-6 pt-4 border-t border-slate-800 text-[11px] text-slate-400 leading-relaxed">
                    {% if status == 'HIT' %}
                        Pembacaan RAM menghemat waktu pemrosesan hingga ~99.9%.
                    {% else %}
                        Pencarian pertama memerlukan pembacaan mekanis I/O Disk RDBMS.
                    {% endif %}
                </div>
            </div>

        </div>
        {% endif %}

    </div>
</body>
</html>
"""

@app.route('/')
def index():
    return render_template_string(HTML_TEMPLATE)

@app.route('/search')
def search():
    trx_id = request.args.get('id', '').strip()
    if not trx_id:
        return render_template_string(HTML_TEMPLATE)
    
    start_time = time.time()
    waktu_sekarang = time.time()

    # 1. CEK CACHE PYTHON (Mekanisme Cache-Aside)
    if trx_id in simulasi_redis_ram:
        if waktu_sekarang < simulasi_ttl_store.get(trx_id, 0):
            data_cache = simulasi_redis_ram[trx_id]
            sisa_ttl = int(simulasi_ttl_store[trx_id] - waktu_sekarang)
            
            time.sleep(random.uniform(0.00005, 0.00009))
            
            latency = round((time.time() - start_time) * 1000, 4)
            return render_template_string(
                HTML_TEMPLATE,
                data=data_cache,
                status="HIT",
                latency=latency,
                ttl_info=f"Aktif ({sisa_ttl}s)",
                trx_id=trx_id
            )
        else:
            del simulasi_redis_ram[trx_id]
            del simulasi_ttl_store[trx_id]

    # 2. KONDISI CACHE MISS (SQLite Disk)
    try:
        conn = sqlite3.connect('bank_data.db')
        conn.row_factory = sqlite3.Row
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM transaksi WHERE trx_id = ?", (trx_id,))
        row = cursor.fetchone()
        conn.close()

        if row:
            res = dict(row)
            
            simulasi_redis_ram[trx_id] = res
            simulasi_ttl_store[trx_id] = waktu_sekarang + TTL_DURASI
            
            time.sleep(random.uniform(0.035, 0.065))
            
            latency = round((time.time() - start_time) * 1000, 4)
            return render_template_string(
                HTML_TEMPLATE,
                data=res,
                status="MISS",
                latency=latency,
                ttl_info="Dibuat Baru (60s)",
                trx_id=trx_id
            )
        else:
            return render_template_string(
                HTML_TEMPLATE, 
                error_msg=f"ID Transaksi ({trx_id}) tidak terdaftar!",
                trx_id=trx_id
            )

    except sqlite3.OperationalError:
        return render_template_string(
            HTML_TEMPLATE, 
            error_msg="Error: File bank_data.db belum dibuat. Jalankan db.py terlebih dahulu!"
        )

if __name__ == '__main__':
    app.run(debug=True, port=5000)