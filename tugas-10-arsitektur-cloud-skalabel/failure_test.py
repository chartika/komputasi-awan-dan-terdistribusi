
import urllib.request
import threading
import time
from collections import Counter
from concurrent.futures import ThreadPoolExecutor

TARGET_URL = "http://localhost:8080/"
TOTAL_REQUESTS = 300
CONCURRENCY = 30
BATCH_DELAY = 3.0

hasil = Counter()
lock = threading.Lock()


def kirim_request():
    try:
        with urllib.request.urlopen(TARGET_URL, timeout=5) as resp:
            body = resp.read().decode()
            instance_id = body.split(":", 1)[1].strip()

            with lock:
                hasil[instance_id] += 1

    except Exception:
        with lock:
            hasil["ERROR"] += 1


def main():
    total_batch = TOTAL_REQUESTS // CONCURRENCY

    print("FAILURE TEST - HORIZONTAL SCALING")
    print(f"Total request: {TOTAL_REQUESTS}")
    print(f"Concurrency: {CONCURRENCY}")
    print("Pengujian dimulai dalam 5 detik...")
    time.sleep(5)

    start = time.time()

    with ThreadPoolExecutor(max_workers=CONCURRENCY) as executor:
        for batch in range(total_batch):
            futures = [
                executor.submit(kirim_request)
                for _ in range(CONCURRENCY)
            ]

            for future in futures:
                future.result()

            print(
                f"Batch {batch + 1}/{total_batch} selesai "
                f"| Berhasil/Error: {sum(hasil.values())}"
            )

            if batch < total_batch - 1:
                time.sleep(BATCH_DELAY)

    durasi = time.time() - start

    print(f"\nSelesai dalam {durasi:.2f} detik")
    print("Distribusi hasil:")
    for instance_id, jumlah in hasil.most_common():
        print(f"  {instance_id}: {jumlah} request")

    print(f"\nTotal request tercatat: {sum(hasil.values())}")


if __name__ == "__main__":
    main()
