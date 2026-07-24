from scapy.all import rdpcap
from scapy.layers.inet import IP
import pandas as pd 
from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeClassifier
from sklearn.metrics import accuracy_score
import joblib

nama_file = "sample_ddos.pcap"
print(f" AI sedang membaca file jaringan: {nama_file}...")
paket_data = rdpcap(nama_file)

list_paket = []
for pkt in paket_data:
    if pkt.haslayer(IP):
        list_paket.append({
            "protokol": pkt[IP].proto,
            "ukuran_bytes": len(pkt)
        })

df = pd.DataFrame(list_paket)

df['label'] = df['ukuran_bytes'].apply(lambda x: 1 if x > 100 else 0)

X = df[['protokol', 'ukuran_bytes']]
y = df['label']

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

print(" AI sedang melatih otaknya untuk mengenali pola serangan...")
model = DecisionTreeClassifier()
model.fit(X_train, y_train)

prediksi = model.predict(X_test)
akurasi = accuracy_score(y_test, prediksi)

print("PROSES TRAINING SELESAI!")
print("=======================================================")
print(f" Akurasi Kecerdasan AI lo: {akurasi * 100:.2f}%")
print("=======================================================")

joblib.dump(model, 'model_ddos.joblib')
print(" SUKSES! Otak AI berhasil dibungkus jadi 'model_ddos.joblib'!")