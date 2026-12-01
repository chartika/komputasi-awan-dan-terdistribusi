# Jurnal Proses — Tugas 10

## Setup Nginx & multi-instance
Pada tugas ini, kami membuat simulasi load balancing menggunakan Docker, Docker Compose, dan Nginx. Tujuannya adalah menjalankan beberapa instance aplikasi agar request yang masuk tidak hanya ditangani oleh satu instance, tetapi dapat dibagikan ke beberapa instance aplikasi.

Aplikasi dibuat menggunakan Python dengan HTTP server sederhana. Setiap instance akan memberikan response berupa ID masing-masing, sehingga dapat diketahui instance mana yang menangani request.

Beberapa konfigurasi yang digunakan dalam pengerjaan ini adalah:

- **Dockerfile:** Menggunakan image `python:3.12-slim` sebagai dasar container. Direktori kerja diatur ke `/app`, kemudian file `app.py` disalin ke dalam container dan dijalankan menggunakan Python.
- **app.py:** Menggunakan modul `http.server` untuk membuat HTTP server. ID instance diambil dari environment variable `INSTANCE_ID`, sedangkan port server diambil dari environment variable `PORT`. Ketika menerima request, aplikasi memberikan response berupa ID instance yang menangani request tersebut.
- **Nginx:** Digunakan sebagai load balancer untuk menerima request dari pengguna dan meneruskannya ke instance aplikasi. Konfigurasi upstream menggunakan nama `app_backend` yang berisi daftar server aplikasi.
- **Docker Compose:** Digunakan untuk menjalankan beberapa container aplikasi dan Nginx secara bersamaan. Setiap service aplikasi memiliki `INSTANCE_ID` yang berbeda, yaitu `app1`, `app2`, `app3`, dan `app4`.

Nginx menerima request melalui port 80 di dalam container yang dipetakan ke port 8080 pada komputer lokal. Selanjutnya, request diteruskan ke aplikasi melalui port 8000.

**Kendala saat konfigurasi upstream:**

Kendala yang dialami adalah menyesuaikan nama service pada konfigurasi upstream Nginx dengan nama service yang ada di `docker-compose.yml`. Selain itu, jumlah server yang didaftarkan pada upstream harus sesuai dengan jumlah instance yang sedang dijalankan.

Kesalahan dalam penulisan nama service atau konfigurasi upstream dapat menyebabkan Nginx tidak dapat meneruskan request ke aplikasi. Oleh karena itu, konfigurasi Nginx dan Docker Compose perlu diperiksa kembali agar semua service dapat terhubung dengan benar.

## Hasil Load Test Horizontal (3 instance)
Pada tahap ini, pengujian dilakukan menggunakan tiga instance aplikasi, yaitu `app1`, `app2`, dan `app3`. Ketiga instance dijalankan menggunakan Docker Compose dan dihubungkan melalui Nginx sebagai load balancer.

Pengujian dilakukan menggunakan file `load_test.py` dengan mengirimkan total 300 request dan concurrency sebanyak 30. Artinya, request dikirimkan secara bersamaan dengan batas 30 thread aktif pada setiap kelompok pengiriman.

Setiap request dikirimkan ke alamat `http://localhost:8080/`, kemudian response dari aplikasi dibaca untuk mengambil ID instance yang menangani request. Hasilnya disimpan menggunakan `Counter` agar jumlah request yang diterima setiap instance dapat dihitung.

Pada konfigurasi Nginx, metode load balancing yang digunakan adalah Round Robin secara default. Metode ini membagikan request secara bergantian ke server yang terdaftar pada upstream.

**Distribusi request per instance:**

- app1: ... request
- app2: ... request
- app3: ... request
- ERROR: ... request

Berdasarkan hasil pengujian, dapat diamati pembagian request yang diterima oleh masing-masing instance. Pengujian ini bertujuan untuk memastikan bahwa Nginx dapat meneruskan request ke beberapa instance aplikasi, bukan hanya ke satu instance saja.

## Hasil Setelah Scale-up (4 instance)
Setelah pengujian dengan tiga instance, dilakukan scale-up dengan menambahkan satu instance aplikasi, yaitu `app4`. Dengan penambahan tersebut, jumlah instance yang digunakan menjadi empat.

Penambahan dilakukan dengan menambahkan service `app4` pada `docker-compose.yml`. Service tersebut menggunakan Dockerfile yang sama dengan instance lainnya, tetapi memiliki environment variable `INSTANCE_ID=app4` agar dapat dibedakan dari instance lain.

Selain itu, konfigurasi upstream pada Nginx juga diperbarui dengan menambahkan `server app4:8000;`. Dengan demikian, Nginx memiliki empat server yang dapat menerima request.

Setelah konfigurasi diperbarui, pengujian kembali dilakukan menggunakan `load_test.py` dengan total 300 request dan concurrency sebanyak 30. Hasil pengujian kemudian dibandingkan dengan pengujian sebelumnya yang menggunakan tiga instance.

**Distribusi request per instance:**

- app1: ... request
- app2: ... request
- app3: ... request
- app4: ... request
- ERROR: ... request

Dari hasil pengujian, dapat dilihat apakah request sudah terdistribusi ke empat instance aplikasi. Penambahan instance memberikan tambahan kapasitas untuk menangani request secara bersamaan. Hasil pengujian tiga dan empat instance dapat digunakan untuk melihat perubahan distribusi beban setelah dilakukan horizontal scaling.

## Hasil Vertical Scaling (1 instance besar)
Vertical scaling merupakan pendekatan untuk meningkatkan kapasitas satu instance aplikasi dengan menambahkan resource seperti CPU dan memory, tanpa menambah jumlah instance.

Pada pengujian ini, vertical scaling digunakan sebagai pembanding terhadap horizontal scaling. Pada horizontal scaling, kapasitas ditingkatkan dengan menambah jumlah instance aplikasi, sedangkan pada vertical scaling kapasitas ditingkatkan melalui penambahan resource pada satu instance.

**Latensi/kegagalan dibanding horizontal:**

Hasil pengujian digunakan untuk membandingkan waktu respons dan jumlah request yang gagal pada kedua pendekatan scaling.

- Latensi vertical scaling: ... detik
- Latensi horizontal scaling: ... detik
- Request berhasil: ... request
- Request gagal: ... request

Berdasarkan hasil pengujian, dapat diketahui perbedaan kemampuan vertical scaling dan horizontal scaling dalam menangani request. Vertical scaling berfokus pada peningkatan resource satu instance, sedangkan horizontal scaling menambah jumlah instance agar beban kerja dapat dibagikan.

## Log Penggunaan AI (Level 2)

> Wajib diisi sesuai kebijakan Level 2 di [`../RUBRIK-UMUM.md`](../RUBRIK-UMUM.md). Tulis "Tidak memakai AI" pada baris pertama jika memang tidak dipakai. Hanya untuk brainstorming ide/outline — bukan untuk kode/analisis/teks akhir.


| Tanggal | Tool AI | Prompt yang Diberikan | Ringkasan Saran/Ide AI | Bagaimana Diolah Menjadi Tulisan/Kode Sendiri |
|---|---|---|---|---|
| 1 Desember 2026 | Claude | Analisis tugas 10 dengan ketentuan penggunaan AI Level 2. Berikan panduan lengkap untuk mengerjakan tugas dan jelaskan alur pengerjaannya. | Memberikan penjelasan mengenai konsep load balancing, alur kerja Docker, Nginx, multi-instance, serta tahapan pengerjaan tugas. | Menggunakan penjelasan tersebut sebagai panduan untuk memahami tugas, kemudian mengerjakan bagian TODO dan menyesuaikan konfigurasi berdasarkan pemahaman sendiri. |
| 1 Desember 2026 | ChatGPT | Membantu merapikan dan menyusun jurnal proses tugas 10 berdasarkan konfigurasi dan hasil pengerjaan. | Memberikan saran penyusunan jurnal agar penjelasan lebih terstruktur dan mudah dipahami. | Menyesuaikan isi jurnal dengan konfigurasi, proses, dan hasil pengerjaan kelompok. |
