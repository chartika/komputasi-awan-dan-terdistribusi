
# Tugas 12 (Pekan 12) — Implementasi PaaS

**Materi terkait:** Platform as a Service (PaaS).

## Studi Kasus

Pengembang FoodGo ingin fokus menulis **kode aplikasi Python** tanpa mau mengurus sistem operasi server, *patching* keamanan, atau konfigurasi web server — inilah nilai jual utama PaaS dibanding IaaS (Tugas 11).

Pada tugas ini, kelompok kami mengimplementasikan aplikasi web sederhana bernama FoodGo menggunakan Python dan framework Flask. Aplikasi kemudian di-deploy menggunakan platform PaaS, yaitu PythonAnywhere. Dengan menggunakan PaaS, pengembang dapat lebih fokus pada pengembangan aplikasi tanpa harus mengelola seluruh infrastruktur server secara manual.

## Catatan Biaya (Baca Sebelum Mulai)

Berbeda dari tugas lain di repo ini, tugas ini **memang perlu mendaftar akun** di penyedia PaaS — tapi tetap **gratis, tanpa tagihan**, selama kalian pakai tingkatan *free tier* dan tidak memasukkan data kartu pembayaran ke fitur berbayar. Rekomendasi platform yang **tidak meminta kartu kredit sama sekali** untuk tier gratis:

- **[Render](https://render.com/)** — free tier "Web Service", cukup daftar pakai akun GitHub, tidak perlu kartu kredit.
- **[PythonAnywhere](https://www.pythonanywhere.com/)** — free tier "Beginner", tidak perlu kartu kredit.

Jika kelompok kalian ingin coba platform lain (Railway, Fly.io, dll.) yang mungkin meminta verifikasi kartu, itu **pilihan opsional dan risiko kalian sendiri** — pastikan paham batas *free tier*-nya dan set budget alert, jangan sampai tertagih. Dosen **tidak mewajibkan** platform yang meminta kartu kredit.

## Tugas Kelompok

1. Gunakan skeleton aplikasi web sederhana di `app/app.py` (Flask) — lengkapi TODO agar aplikasi menampilkan info dasar (mis. nama kelompok, waktu server, dan endpoint `/health`).

   Aplikasi FoodGo dibuat menggunakan Flask dengan beberapa informasi dasar, yaitu nama aplikasi, nama kelompok, waktu server, dan status aplikasi. Selain itu, terdapat endpoint `/health` yang digunakan untuk memeriksa apakah aplikasi berjalan dengan baik.

2. **Uji lokal dulu** sebelum deploy:

   ```bash
   cd app
   python3 -m venv venv && source venv/bin/activate
   pip install -r requirements.txt
   python3 app.py
   # buka http://localhost:5000
   ```

   Pengujian lokal telah berhasil dilakukan. Halaman utama dapat dibuka melalui browser pada alamat `http://localhost:5000`. Informasi aplikasi dapat ditampilkan dengan baik dan endpoint `/health` juga memberikan respons JSON dengan status `ok`.

3. Deploy ke platform PaaS pilihan kalian (ikuti tutorial resmi platform tsb — umumnya: hubungkan repo GitHub kalian, platform otomatis build & jalankan tanpa kalian mengatur OS/web server).

   Platform yang digunakan kelompok kami adalah PythonAnywhere. Platform ini dipilih karena menyediakan layanan hosting aplikasi Python dengan paket gratis yang dapat digunakan tanpa kartu kredit. Sebelum memilih PythonAnywhere, kelompok sempat mempertimbangkan Render, tetapi kemudian memilih PythonAnywhere karena proses pendaftaran dan penggunaannya lebih sesuai dengan kondisi kelompok.

   Proses deployment dilakukan dengan membuat akun PythonAnywhere, menyiapkan aplikasi Flask, mengatur direktori aplikasi, membuat virtual environment, menginstal dependency, serta mengatur konfigurasi WSGI agar aplikasi dapat dijalankan oleh platform.

4. Catat **link aplikasi yang aktif** (URL publik) di `README.md`.

   Aplikasi FoodGo berhasil di-deploy dan dapat diakses melalui URL berikut:

   - Halaman utama: https://tika.pythonanywhere.com/
   - Endpoint health check: https://tika.pythonanywhere.com/health

5. Tulis analisis: apa saja yang **tidak perlu kalian urus sendiri** dibanding jika ini dideploy manual sebagai IaaS di Tugas 11 (mis. OS patching, instalasi web server, konfigurasi port, TLS/HTTPS otomatis).

   Dengan menggunakan PaaS, kelompok tidak perlu mengelola sistem operasi server secara langsung, melakukan pembaruan sistem operasi, maupun memasang web server secara manual. Platform sudah menyediakan lingkungan untuk menjalankan aplikasi dan fasilitas hosting agar aplikasi dapat diakses melalui internet.

   Kelompok tetap bertanggung jawab terhadap kode aplikasi, dependency yang digunakan, konfigurasi aplikasi, serta pengujian fungsi aplikasi. Hal ini berbeda dengan IaaS yang memberikan kontrol lebih besar terhadap server, tetapi mengharuskan pengguna mengelola lebih banyak kebutuhan infrastruktur.

## Analisis yang Wajib Ditulis di `README.md`

1. Link aplikasi yang aktif + screenshot aplikasi diakses dari browser.

   Aplikasi FoodGo telah berhasil di-deploy menggunakan PythonAnywhere dan dapat diakses melalui browser.

   **Link aplikasi:**
   https://tika.pythonanywhere.com/

   **Link endpoint health check:**
   https://tika.pythonanywhere.com/health

   Screenshot halaman utama aplikasi dan endpoint health check disimpan di folder `bukti/`.

   **Screenshot halaman utama FoodGo:**

   ![Halaman utama FoodGo](bukti/foodgo-live.png)

   **Screenshot endpoint health check:**

   ![Endpoint Health Check](bukti/health-check.png)

   **Screenshot dashboard PythonAnywhere:**

   ![Dashboard PythonAnywhere](bukti/dashboard-pythonanywhere.png)

2. Tabel perbandingan **tanggung jawab kalian vs tanggung jawab platform** (kaitkan ke *Shared Responsibility* yang akan dibahas lebih dalam di Tugas 14).

   Berikut merupakan perbandingan tanggung jawab kelompok dan platform PythonAnywhere dalam menjalankan aplikasi FoodGo.

   | Aspek | Tanggung Jawab Kelompok | Tanggung Jawab Platform PaaS |
   |---|---|---|
   | Kode aplikasi | Membuat, mengembangkan, dan memperbaiki kode aplikasi Flask. | Menyediakan lingkungan untuk menjalankan aplikasi. |
   | Framework dan library | Menentukan serta menginstal Flask dan dependency yang dibutuhkan. | Menyediakan lingkungan yang mendukung aplikasi Python. |
   | Sistem operasi | Tidak perlu mengelola sistem operasi server secara langsung. | Mengelola sistem operasi dan infrastruktur dasar platform. |
   | Keamanan | Menjaga keamanan kode dan konfigurasi aplikasi. | Mengelola keamanan infrastruktur yang menjadi tanggung jawab platform. |
   | Web server | Tidak perlu melakukan instalasi web server secara manual. | Menyediakan layanan hosting agar aplikasi dapat diakses melalui web. |
   | Konfigurasi aplikasi | Mengatur direktori aplikasi, virtual environment, dan konfigurasi WSGI. | Menyediakan fasilitas konfigurasi dan pengelolaan aplikasi. |
   | Deployment | Menyiapkan aplikasi dan memastikan aplikasi dapat dijalankan. | Menyediakan lingkungan untuk menjalankan aplikasi. |
   | Monitoring | Memeriksa fungsi aplikasi melalui halaman utama dan endpoint `/health`. | Menyediakan dashboard untuk mengelola aplikasi. |

   Berdasarkan tabel tersebut, dapat diketahui bahwa penggunaan PaaS membagi tanggung jawab antara pengembang dan penyedia platform. Kelompok tetap bertanggung jawab terhadap aplikasi yang dibuat, sedangkan PythonAnywhere menangani infrastruktur dasar yang diperlukan untuk menjalankan aplikasi.

   Jika dibandingkan dengan IaaS, pengembang pada IaaS perlu melakukan lebih banyak konfigurasi secara mandiri, seperti menyiapkan sistem operasi, memasang web server, melakukan pembaruan keamanan, dan mengatur lingkungan server. Sementara itu, pada PaaS, sebagian besar kebutuhan infrastruktur tersebut telah disediakan oleh platform.

   Pembagian tanggung jawab ini berkaitan dengan konsep *Shared Responsibility*, yaitu tanggung jawab keamanan dan pengelolaan layanan dibagi antara pengguna dan penyedia platform sesuai dengan bagian yang dikelola masing-masing.

3. Apa yang terjadi jika aplikasi kalian butuh **library sistem operasi khusus** yang tidak didukung platform PaaS (mis. driver khusus) — jelaskan kapan justru IaaS/kontainer custom (Tugas 11) lebih tepat dibanding PaaS.

   Jika aplikasi membutuhkan library sistem operasi khusus yang tidak didukung oleh platform PaaS, proses deployment dapat mengalami kendala. Hal ini karena pengguna PaaS umumnya memiliki batasan dalam mengakses dan mengubah sistem operasi server secara langsung.

   Contohnya, aplikasi membutuhkan driver perangkat keras, modul kernel, atau library tertentu yang memerlukan konfigurasi khusus pada sistem operasi. Jika komponen tersebut tidak tersedia dan tidak dapat dipasang melalui fasilitas yang diberikan platform, aplikasi mungkin tidak dapat berjalan dengan semestinya.

   Dalam kondisi tersebut, penggunaan IaaS atau kontainer custom lebih tepat karena memberikan kontrol yang lebih besar terhadap lingkungan aplikasi. Pengembang dapat mengatur sistem operasi, memasang library khusus, dan menyesuaikan konfigurasi server sesuai kebutuhan aplikasi.

   Namun, penggunaan IaaS juga membuat pengembang memiliki tanggung jawab lebih besar dalam mengelola server, termasuk pembaruan sistem operasi, keamanan, dan konfigurasi web server.

   Pada aplikasi FoodGo, penggunaan PaaS masih sesuai karena aplikasi hanya membutuhkan Python dan Flask serta tidak memerlukan library sistem operasi khusus. Dengan demikian, PythonAnywhere dapat digunakan untuk menjalankan aplikasi tanpa perlu mengelola infrastruktur server secara manual.

## Struktur Submission

```text
tugas-12-implementasi-paas/
├── README.md      # Link aplikasi aktif + analisis
├── JURNAL.md       # Kendala saat deploy (error build, dsb)
├── app/
│   ├── app.py
│   └── requirements.txt
└── bukti/          # Screenshot aplikasi live + dashboard platform PaaS
```

## Rubrik Penilaian (Tugas 12)

| Komponen | Bobot | Kriteria |
|---|---|---|
| Aplikasi berhasil di-deploy & aktif | 40% | Link diakses dosen/asisten dan benar-benar berfungsi saat penilaian |
| Analisis tanggung jawab PaaS vs IaaS | 30% | Perbandingan konkret, bukan definisi umum |
| Bukti proses deploy | 15% | Screenshot dashboard platform, log build |
| Proses & kontribusi kelompok | 15% | `JURNAL.md`, commit history |

## Batasan Penggunaan AI (Level 2)

Kebijakan **Level 2 (AI Assisted Idea Generation & Structuring)** berlaku — lihat [`../RUBRIK-UMUM.md`](../RUBRIK-UMUM.md). Boleh bertanya ke AI langkah umum deploy ke platform PaaS untuk orientasi awal; **tidak boleh** meminta AI menuliskan isi `# TODO` di `app/app.py` atau menuliskan analisis akhir tanggung jawab PaaS vs IaaS. Catat pemakaian AI di "Log Penggunaan AI" pada `JURNAL.md`.

- Karena hasil akhirnya adalah link publik yang bisa dicek langsung, dosen/asisten akan mengakses aplikasi kalian **secara langsung saat penilaian** — pastikan tetap aktif (tidak di-sleep karena tidak dipakai lama, atau kalian tahu cara membangunkannya) sampai jadwal penilaian selesai.
- `JURNAL.md` wajib mencatat langkah konfigurasi apa saja yang dilakukan di dashboard platform (bukan cuma "klik deploy") beserta screenshot tiap langkah penting di `bukti/`.
