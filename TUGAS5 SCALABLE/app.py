import http.server
import socketserver
import json
import time
from datetime import datetime

PORT = 8501

# State Database di Memori Server
state = {
    "ms_master": [],
    "ms_slave1": [],
    "ms_slave2": [],
    "master_alive": True,
    "logs": []
}

HTML_TEMPLATE = """<!DOCTYPE html>
<html lang="id">
<head>
    <meta charset="UTF-8">
    <title>Dashboard Replikasi Database</title>
    <script src="https://cdn.tailwindcss.com"></script>
    <link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.4.0/css/all.min.css">
    <style>
        ::-webkit-scrollbar { width: 5px; }
        ::-webkit-scrollbar-track { background: #0f172a; }
        ::-webkit-scrollbar-thumb { background: #334155; border-radius: 10px; }
    </style>
</head>
<body class="bg-slate-950 text-slate-100 min-h-screen p-6 font-sans">
    <div class="max-w-7xl mx-auto space-y-6">
        
        <!-- HEADER -->
        <header class="flex justify-between items-center bg-slate-900/80 p-6 rounded-2xl border border-slate-800 shadow-xl">
            <div>
                <h1 class="text-2xl font-bold text-transparent bg-clip-text bg-gradient-to-r from-blue-400 to-emerald-400">
                    <i class="fa-solid fa-server mr-2"></i>Simulasi Cluster Replikasi Database
                </h1>
                <p class="text-xs text-slate-400 mt-1">Single File Python App — Port 8501</p>
            </div>
            <div id="masterBadge" class="px-4 py-2 rounded-xl text-xs font-bold uppercase flex items-center gap-2">
                <span id="masterStatusText">Loading...</span>
            </div>
        </header>

        <!-- KONTEN UTAMA -->
        <div class="grid grid-cols-1 lg:grid-cols-12 gap-6">
            
            <!-- PANEL KONTROL -->
            <div class="lg:col-span-4 bg-slate-900/50 p-6 rounded-2xl border border-slate-800 space-y-4">
                <h3 class="font-semibold text-slate-200 text-sm tracking-wider uppercase flex items-center gap-2">
                    <i class="fa-solid fa-sliders text-blue-400"></i> Panel Kontrol
                </h3>

                <div>
                    <label class="text-xs text-slate-400 block mb-1">Mode Replikasi</label>
                    <select id="mode" class="w-full bg-slate-950 border border-slate-800 rounded-xl p-3 text-sm focus:border-blue-500 outline-none">
                        <option value="async">⚡ Asinkron (Cepat / Respons Instan)</option>
                        <option value="sync">🔒 Sinkron (Tunggu Konfirmasi Slave)</option>
                    </select>
                </div>

                <div>
                    <label class="text-xs text-slate-400 block mb-1">Simulasi Latensi Jaringan (ms)</label>
                    <input type="number" id="delay" value="500" class="w-full bg-slate-950 border border-slate-800 rounded-xl p-3 text-sm focus:border-blue-500 outline-none">
                </div>

                <div>
                    <label class="text-xs text-slate-400 block mb-1">ID Transaksi & Nama Item</label>
                    <div class="grid grid-cols-2 gap-2">
                        <input type="text" id="trxId" placeholder="TRX-101" class="bg-slate-950 border border-slate-800 rounded-xl p-3 text-sm outline-none">
                        <input type="text" id="itemName" value="Laptop Gaming" class="bg-slate-950 border border-slate-800 rounded-xl p-3 text-sm outline-none">
                    </div>
                </div>

                <div class="pt-2 space-y-2">
                    <button onclick="kirimTransaksi()" class="w-full bg-blue-600 hover:bg-blue-500 text-white font-medium py-3 rounded-xl shadow-lg transition">
                        <i class="fa-solid fa-paper-plane mr-2"></i> Kirim Write Operation
                    </button>
                    <button onclick="toggleFailover()" class="w-full bg-amber-500/10 hover:bg-amber-500/20 text-amber-400 border border-amber-500/30 font-medium py-2.5 rounded-xl text-sm transition">
                        <i class="fa-solid fa-bolt mr-2"></i> Simulasi Crash / Failover
                    </button>
                    <button onclick="resetDB()" class="w-full bg-red-500/10 hover:bg-red-500/20 text-red-400 border border-red-500/30 font-medium py-2.5 rounded-xl text-sm transition">
                        <i class="fa-solid fa-rotate-left mr-2"></i> Reset Database
                    </button>
                </div>
            </div>

            <!-- CLUSTER DISPLAY -->
            <div class="lg:col-span-8 space-y-6">
                <!-- NODES -->
                <div class="grid grid-cols-1 md:grid-cols-3 gap-4">
                    <!-- Master -->
                    <div class="bg-slate-900/40 border border-red-500/30 p-4 rounded-2xl">
                        <div class="flex justify-between items-center mb-3">
                            <span class="text-xs font-bold text-red-400 uppercase"><i class="fa-solid fa-database mr-1"></i> Master</span>
                            <span class="text-[10px] bg-red-500/20 text-red-300 px-2 py-0.5 rounded-full">Read/Write</span>
                        </div>
                        <div id="masterData" class="space-y-2 max-h-48 overflow-y-auto pr-1 text-xs"></div>
                    </div>

                    <!-- Slave 1 -->
                    <div class="bg-slate-900/40 border border-blue-500/30 p-4 rounded-2xl">
                        <div class="flex justify-between items-center mb-3">
                            <span class="text-xs font-bold text-blue-400 uppercase"><i class="fa-solid fa-hard-drive mr-1"></i> Slave 1</span>
                            <span class="text-[10px] bg-blue-500/20 text-blue-300 px-2 py-0.5 rounded-full">Read Only</span>
                        </div>
                        <div id="slave1Data" class="space-y-2 max-h-48 overflow-y-auto pr-1 text-xs"></div>
                    </div>

                    <!-- Slave 2 -->
                    <div class="bg-slate-900/40 border border-blue-500/30 p-4 rounded-2xl">
                        <div class="flex justify-between items-center mb-3">
                            <span class="text-xs font-bold text-blue-400 uppercase"><i class="fa-solid fa-hard-drive mr-1"></i> Slave 2</span>
                            <span class="text-[10px] bg-blue-500/20 text-blue-300 px-2 py-0.5 rounded-full">Read Only</span>
                        </div>
                        <div id="slave2Data" class="space-y-2 max-h-48 overflow-y-auto pr-1 text-xs"></div>
                    </div>
                </div>

                <!-- CONSOLE LOG -->
                <div class="bg-slate-900/80 rounded-2xl border border-slate-800 p-4">
                    <h4 class="text-xs font-bold text-slate-400 uppercase mb-2 flex items-center gap-2">
                        <i class="fa-solid fa-terminal text-emerald-400"></i> Log Aktivitas Server
                    </h4>
                    <div id="logBox" class="font-mono text-xs text-emerald-400 h-36 overflow-y-auto space-y-1"></div>
                </div>
            </div>
        </div>
    </div>

    <script>
        async function updateUI() {
            try {
                const res = await fetch('/api/state');
                const data = await res.json();

                const badge = document.getElementById('masterBadge');
                const text = document.getElementById('masterStatusText');
                
                if (data.master_alive) {
                    badge.className = "px-4 py-2 rounded-xl text-xs font-bold bg-emerald-500/10 text-emerald-400 border border-emerald-500/30 flex items-center gap-2";
                    text.innerText = "🔴 Master Active";
                } else {
                    badge.className = "px-4 py-2 rounded-xl text-xs font-bold bg-red-500/10 text-red-400 border border-red-500/30 flex items-center gap-2";
                    text.innerText = "❌ Master Offline (Slave 1 Promoted)";
                }

                document.getElementById('masterData').innerHTML = renderList(data.ms_master);
                document.getElementById('slave1Data').innerHTML = renderList(data.ms_slave1);
                document.getElementById('slave2Data').innerHTML = renderList(data.ms_slave2);
                document.getElementById('logBox').innerHTML = data.logs.length ? data.logs.map(l => `<div>${l}</div>`).join('') : '<span class="text-slate-600">Sistem siap.</span>';
            } catch (e) {}
        }

        function renderList(list) {
            if (!list.length) return '<div class="text-slate-600 italic">Belum ada data</div>';
            return list.map(item => `
                <div class="bg-slate-950/60 p-2.5 rounded-xl border border-slate-800/80 flex justify-between items-center">
                    <div>
                        <span class="font-bold text-slate-200">${item.id}</span>
                        <span class="text-slate-400 block text-[10px]">${item.item}</span>
                    </div>
                    <span class="text-[10px] text-slate-500">${item.waktu}</span>
                </div>
            `).join('');
        }

        async function kirimTransaksi() {
            const id = document.getElementById('trxId').value || 'TRX-' + Math.floor(Math.random() * 899 + 100);
            const item = document.getElementById('itemName').value;
            const mode = document.getElementById('mode').value;
            const delay = document.getElementById('delay').value;

            await fetch('/api/write', {
                method: 'POST',
                headers: { 'Content-Type': 'application/json' },
                body: JSON.stringify({ id, item, mode, delay })
            });
            document.getElementById('trxId').value = '';
            updateUI();
        }

        async function toggleFailover() {
            await fetch('/api/failover', { method: 'POST' });
            updateUI();
        }

        async function resetDB() {
            await fetch('/api/reset', { method: 'POST' });
            updateUI();
        }

        setInterval(updateUI, 1000);
        updateUI();
    </script>
</body>
</html>
"""

class ReplicationHandler(http.server.BaseHTTPRequestHandler):
    def do_GET(self):
        if self.path == '/':
            self.send_response(200)
            self.send_header('Content-Type', 'text/html; charset=utf-8')
            self.end_headers()
            self.wfile.write(HTML_TEMPLATE.encode('utf-8'))
        elif self.path == '/api/state':
            self.send_response(200)
            self.send_header('Content-Type', 'application/json')
            self.end_headers()
            self.wfile.write(json.dumps(state).encode('utf-8'))
        else:
            self.send_error(404)

    def do_POST(self):
        length = int(self.headers.get('Content-Length', 0))
        body = self.rfile.read(length)
        data = json.loads(body.decode('utf-8')) if body else {}
        now = datetime.now().strftime("%H:%M:%S")

        if self.path == '/api/write':
            mode = data.get('mode', 'async')
            delay = int(data.get('delay', 500)) / 1000.0
            record = {"id": data.get('id'), "item": data.get('item'), "waktu": now}
            
            state["ms_master"].append(record)
            state["logs"].insert(0, f"[{now}] 🔴 Master DB: Menulis transaksi {record['id']}")
            
            if mode == 'sync':
                time.sleep(delay)
                state["ms_slave1"].append(record)
                state["ms_slave2"].append(record)
                state["logs"].insert(0, f"[{now}] 🔵 Slave 1 & 2: Replikasi Sinkron Selesai (+{int(delay*1000)}ms)")
            else:
                state["logs"].insert(0, f"[{now}] ⚡ Klien: Respons Instan (Asinkron)")
                state["ms_slave1"].append(record)
                state["ms_slave2"].append(record)

        elif self.path == '/api/failover':
            state["master_alive"] = not state["master_alive"]
            status = "🚨 FAILOVER: Master Down! Slave 1 mengambil alih." if not state["master_alive"] else "🟢 RECOVERY: Master Utama kembali online."
            state["logs"].insert(0, f"[{now}] {status}")

        elif self.path == '/api/reset':
            state["ms_master"].clear()
            state["ms_slave1"].clear()
            state["ms_slave2"].clear()
            state["logs"].clear()
            state["master_alive"] = True
            state["logs"].insert(0, f"[{now}] 🗑️ Sistem di-reset.")

        self.send_response(200)
        self.send_header('Content-Type', 'application/json')
        self.end_headers()
        self.wfile.write(json.dumps({"status": "ok"}).encode('utf-8'))

    def log_message(self, format, *args):
        return  # Menyembunyikan log bawaan HTTP di terminal agar bersih

print(f"🚀 Server Aktif! Buka browser di: http://localhost:{PORT}")
with socketserver.TCPServer(("", PORT), ReplicationHandler) as httpd:
    try:
        httpd.serve_forever()
    except KeyboardInterrupt:
        print("\nServer dihentikan.")