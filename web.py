import streamlit as st
import pandas as pd
import numpy as np
import joblib
import time

st.set_page_config(page_title="AI DDos Detector", page_icon="🛡️", layout="wide")
st.title("🛡️ Sistem Deteksi DDos Real-Time Berbasis AI")
st.subheader("Monitoring Lalu Lintas Jaringan & Deteksi Serangan Otomatis")
st.write("Aplikasi ini menggunakan otak AI dari model Decision Tree untuk menganalisis paket data.")

@st.cache_resource
def load_model():
    return joblib.load('model_ddos.joblib')

try:
    model = load_model()
    st.success("Otak AI (Model) berhasil dimuat ke dalam server web!")
except:
    st.error("Gagal memuat model. Pastikan file 'model_ddos.joblib' ada di folder proyek lu.")

st.sidebar.header("Kontrol Panel")
status_monitoring = st.sidebar.toggle("Mulai Monitoring Jaringan", value=False)

if 'riwayat_trafik' not in st.session_state:
    st.session_state.riwayat_trafik = []

if status_monitoring:
    st.info("Server sedang memantau lalu lintas jaringan secara live...")

    kolom1, kolom2, kolom3 = st.columns(3)
    metric_total = kolom1.empty()
    metric_total = kolom2.empty()
    metric_total = kolom3.empty()

    grafik_placeholder = st.empty()
    
    total_paket = 0
    aman_count = 0
    ddos_count = 0

    for _ in range(50):
        if not status_monitoring:
            break

        proto_acak = np.random.choice([6, 17, 1])
        bytes_acak = int(np.random.choice([40, 54, 64, 1200, 1500], p=[0.3, 0.3, 0.2, 0.1, 0.1]))

        input_data = pd.DataFrame([[proto_acak, bytes_acak]], columns=['protokol', 'ukuran_bytes'])
        prediksi = model.predict(input_data)[0]

        total_paket += 1
        if prediksi == 1:
            status_paket = "TERDETEKSI DDOS!"
            ddos_count += 1
        else:
            status_paket = "Normal"
            aman_count += 1

        metric_total.metric("Total Paket Dipantau", f"{total_paket} pkt")
        metric_total.metric("Trafic Normal", f"{aman_count} pkt")
        metric_total.metric("Serangan DDoS", f"{ddos_count} pkt", delta=f"+{ddos_count}" if ddos_count > 0 else None, delta_color="inverse")

        st.session_state.riwayat_trafik.append({
            "Detik Ke": total_paket,
            "Ukuran Paket (Bytes)": bytes_acak,
            "Kondisi": status_paket
        })

        df_grafik = pd.DataFrame(st.session_state.riwayat_trafik)
        grafik_placeholder.line_chart(df_grafik.set_index("Detik Ke")["Ukuran Paket (Bytes)"])
        
        time.sleep(0.8)

else:
    st.warning("Sistem dalam kondisi Standby. Klik tombol toggle di kiri untuk menyalakan monitoring.")
    if st.session_state.riwayat_trafik:
        st.write("### Ringkasan Data Monitoring Terakhir")
        st.dataframe(pd.DataFrame(st.session_state.riwayat_trafik))