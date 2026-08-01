import streamlit as st
import time

# Konfigurasi Halaman Web
st.set_page_config(page_title="Simulasi Teorema CAP", page_icon="⚡", layout="wide")

st.title("🌐 Simulasi Teorema CAP - Kelompok 4")
st.caption("Scalable Systems Design")

# Pemisahan Halaman menggunakan Tabs
tab1, tab2 = st.tabs([
    "🖥️ Dashboard Simulasi Teorema CAP", 
    "📝 Eksekusi Transaksi Penulisan Data"
])

# =========================================================
# HALAMAN 1: DASHBOARD SIMULASI TEOREMA CAP
# =========================================================
with tab1:
    st.header("Dashboard Topologi Klaster")
    st.write("Atur konfigurasi mode arsitektur dan simulasi partisi jaringan pada klaster di bawah ini.")
    st.divider()

    col_left, col_right = st.columns([1, 2])

    with col_left:
        st.subheader("⚙️ Konfigurasi Arsitektur")
        
        # Pilihan Mode CAP
        st.radio(
            "Pilih Mode Arsitektur CAP:",
            ["CP (Consistency + Partition)", "AP (Availability + Partition)"],
            key="mode_choice",
            help="CP menolak penulisan jika ada node terisolasi. AP tetap menerima penulisan pada node aktif."
        )

        st.subheader("Status Koneksi Network")
        st.checkbox("Node A (Primary)", value=True, key="node_a")
        st.checkbox("Node B (Secondary)", value=True, key="node_b")
        st.checkbox("Node C (Secondary)", value=False, key="node_c", help="Hilangkan centang untuk memicu Partisi Jaringan!")

    with col_right:
        st.subheader("🖥️ Status Visual Topologi Klaster")
        
        c1, c2, c3 = st.columns(3)
        
        def draw_node_card(col, name, is_online):
            if is_online:
                col.success(f"🟢 **{name}**\n\nStatus: ONLINE")
            else:
                col.error(f"🔴 **{name}**\n\nStatus: TERISOLASI (Partitioned)")

        # Menampilkan status dari state
        draw_node_card(c1, "Node A", st.session_state.node_a)
        draw_node_card(c2, "Node B", st.session_state.node_b)
        draw_node_card(c3, "Node C", st.session_state.node_c)


# =========================================================
# HALAMAN 2: EKSEKUSI TRANSAKSI PENULISAN DATA
# =========================================================
with tab2:
    st.header("Form Transaksi Write Data")
    st.write("Uji pengiriman transaksi penulisan data sesuai dengan kondisi node dan mode yang diatur di Dashboard.")
    st.divider()

    col_input1, col_input2 = st.columns(2)
    with col_input1:
        key_input = st.text_input("Key Data", value="saldo_user1")
    with col_input2:
        val_input = st.number_input("Value Baru (Rp)", value=7500000, step=500000)

    btn_submit = st.button("🚀 Kirim Request Write Data", use_container_width=True)

    # Logika Simulasi & Respon
    if btn_submit:
        st.divider()
        st.subheader("📊 Hasil Respon Sistem")
        
        # Ambil nilai kondisi dari Tab Dashboard
        mode = "CP" if "CP" in st.session_state.mode_choice else "AP"
        nodes = {
            "Node A": st.session_state.node_a,
            "Node B": st.session_state.node_b,
            "Node C": st.session_state.node_c
        }
        
        has_partition = not all(nodes.values())
        start_time = time.time()
        
        if mode == "CP":
            if has_partition:
                latency = (time.time() - start_time) * 1000 + 42.1
                st.error("❌ **[WRITE REJECTED] Transaksi Ditolak (500 Internal Error)**")
                st.warning("⚠️ Mode **CP** memprioritaskan **Konsistensi Mutlak**. Karena ada node yang terisolasi, transaksi diblokir untuk mencegah timbulnya data ganda/bentrok.")
                st.metric(label="Latency Respons", value=f"{latency:.2f} ms")
            else:
                latency = (time.time() - start_time) * 1000 + 1.2
                st.success("✅ **[WRITE SUCCESS] Transaksi Berhasil disinkronkan ke seluruh Node!**")
                st.metric(label="Latency Respons", value=f"{latency:.2f} ms")

        elif mode == "AP":
            active_count = sum(nodes.values())
            latency = (time.time() - start_time) * 1000 + 0.4
            
            if active_count > 0:
                st.success(f"✅ **[WRITE SUCCESS] Data berhasil ditulis ke {active_count} Node yang aktif!**")
                st.info("ℹ️ Mode **AP** memprioritaskan **Ketersediaan (Availability)**. Node terisolasi akan disinkronkan belakangan (Eventual Consistency).")
                st.metric(label="Latency Respons", value=f"{latency:.2f} ms")
            else:
                st.error("❌ Seluruh Node Offline! Tidak ada node yang bisa menerima penulisan.")