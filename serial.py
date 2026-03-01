import time
import math

# Fungsi komputasi berat
def hitung_kompleks(x):
    hasil = 0
    for i in range(5000):
        hasil += math.sqrt(x ** 2 + i)
    return hasil

def eksekusi_serial(data):
    waktu_mulai = time.time()
    
    hasil_akhir = []
    for item in data:
        hasil_akhir.append(hitung_kompleks(item))
    
    waktu_selesai = time.time()
    
    total_waktu = waktu_selesai - waktu_mulai
    print(f"Waktu eksekusi Serial: {total_waktu:.4f} detik")
    
    return hasil_akhir, total_waktu


if __name__ == '__main__':
    dataset = list(range(1000))
    print("Memulai komputasi SERIAL...")
    eksekusi_serial(dataset)