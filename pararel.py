import time
import math
import concurrent.futures

# Fungsi komputasi berat
def hitung_kompleks(x):
    hasil = 0
    for i in range(5000):
        hasil += math.sqrt(x ** 2 + i)
    return hasil

def eksekusi_paralel(data):
    waktu_mulai = time.time()
    
    # Menggunakan semua core CPU
    with concurrent.futures.ProcessPoolExecutor() as executor:
        hasil_akhir = list(executor.map(hitung_kompleks, data))
    
    waktu_selesai = time.time()
    
    total_waktu = waktu_selesai - waktu_mulai
    print(f"Waktu eksekusi Paralel: {total_waktu:.4f} detik")
    
    return hasil_akhir, total_waktu


if __name__ == '__main__':
    dataset = list(range(1000))
    print("Memulai komputasi PARALEL...")
    eksekusi_paralel(dataset)