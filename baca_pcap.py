from scapy.all import rdpcap
from scapy.layers.inet import IP 
import pandas as pd

nama_file = "sample_ddos.pcap"
print(f"🔄 sedang mengekstrak file: {nama_file}...")
paket_data = rdpcap(nama_file)

list_paket = []

for pkt in paket_data:
    if pkt.haslayer(IP):
        info_paket = {
            "ip_asal": pkt[IP].src,
            "ip_tujuan": pkt[IP].dst,
            "protokol": pkt[IP].proto,
            "ukuran_bytes": len(pkt)
        }
        list_paket.append(info_paket)

df = pd.DataFrame(list_paket)

print(f"🎉 SUKSES! Ini hasil ekstrak data jaringannya:")
print("=============================================================")
print(df.head())
print("=============================================================")
print(f"📊 Total paket yang berhasil diubah jadi tabel: {len(df)} baris")