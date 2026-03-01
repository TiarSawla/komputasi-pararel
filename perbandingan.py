import time
import math
import concurrent.futures

def hitung_kompleks(x):
    hasil = 0
    for i in range(5000):
        hasil += math.sqrt(x ** 2 + i)
    return hasil

def eksekusi_serial(data):
    start = time.time()
    hasil = [hitung_kompleks(x) for x in data]
    end = time.time()
    return hasil, end - start

def eksekusi_paralel(data):
    start = time.time()
    with concurrent.futures.ProcessPoolExecutor() as executor:
        hasil = list(executor.map(hitung_kompleks, data))
    end = time.time()
    return hasil, end - start

if __name__ == '__main__':
    dataset = list(range(1000))

    print("Menjalankan Serial...")
    hasil_serial, waktu_serial = eksekusi_serial(dataset)

    print("Menjalankan Paralel...")
    hasil_paralel, waktu_paralel = eksekusi_paralel(dataset)

    print("\n---- HASIL PERBANDINGAN ----")
    print(f"Waktu Serial  : {waktu_serial:.4f} detik")
    print(f"Waktu Paralel : {waktu_paralel:.4f} detik")

    speedup = waktu_serial / waktu_paralel
    print(f"Speedup       : {speedup:.2f}x lebih cepat")