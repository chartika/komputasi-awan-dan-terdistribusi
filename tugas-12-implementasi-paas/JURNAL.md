# Jurnal Proses — Tugas 12

## Platform PaaS dipilih
- Nama platform & alasan: kelompok kami menggunakan PythonAnywhere untuk melakukan deployment. Awalnya, kami mempertimbangkan untuk menggunakan Render sebagai platform untuk menjalankan aplikasi. Namun, ketika mencoba untuk melakukan proses pendaftaran dan penggunaan, Render meminta metode pempayaran berupa kartu kredit, sehingga kami memutuskan untuk mencari platform alternatif lain yang dapat kami gunakan.

## Kendala saat deploy
- Keterbatasan metode pembayaran pada Render: Pada awalnya, kelompok mempertimbangkan Render sebagai platform deployment. Namun, ketika mencoba menggunakan platform tersebut, terdapat permintaan metode pembayaran berupa kartu kredit. Karena kelompok tidak memiliki kartu kredit, deployment melalui Render tidak dilanjutkan dan kelompok beralih menggunakan PythonAnywhere.
- Penyesuaian konfigurasi aplikasi Flask: Setelah memilih PythonAnywhere, kelompok perlu menyesuaikan konfigurasi agar aplikasi Flask dapat dijalankan melalui layanan WSGI yang disediakan oleh platform. Penyesuaian dilakukan pada file WSGI dengan mengarahkan konfigurasi ke direktori aplikasi FoodGo dan mengimpor objek aplikasi Flask.
- Pengaturan Virtual Environment: Kelompok perlu memastikan bahwa aplikasi menggunakan lingkungan Python virtual yang sesuai agar library yang dibutuhkan, seperti Flask, dapat dikenali oleh platform. Virtual environment yang digunakan pada PythonAnywhere berada di direktori /home/tika/.virtualenvs/paas-env.
- Penyesuaian direktori aplikasi: File konfigurasi WSGI perlu diarahkan ke lokasi folder aplikasi FoodGo yang berada di dalam repository tugas. Hal ini diperlukan agar PythonAnywhere dapat menemukan file app.py dan menjalankan aplikasi dengan benar.
- Keterbatasan masa aktif akun gratis: PythonAnywhere menyediakan paket Beginner secara gratis, tetapi memiliki ketentuan masa aktif website yang perlu diperpanjang secara berkala. Oleh karena itu, kelompok perlu memperhatikan tanggal penonaktifan website agar aplikasi tetap dapat diakses selama proses penilaian.

## Link aplikasi aktif
- **URL Aplikasi/ WEB:** https://tika.pythonanywhere.com/
- **URL Health Check:** https://tika.pythonanywhere.com/health


## Log Penggunaan AI (Level 2)

> Wajib diisi sesuai kebijakan Level 2 di [`../RUBRIK-UMUM.md`](../RUBRIK-UMUM.md). Tulis "Tidak memakai AI" pada baris pertama jika memang tidak dipakai. Hanya untuk brainstorming ide/outline — bukan untuk kode/analisis/teks akhir.

| Tanggal | Tool AI | Prompt yang diberikan | Ringkasan saran/ide AI | Bagaimana diolah jadi tulisan/kode sendiri |
|---|---|---|---|---|
| 27 Desember | Chat GPT | Render harus menggunakan kartu kredit, sedangkan kelompok tidak memiliki kartu kredit. Berikan rekomendasi alternatif platform PaaS yang dapat digunakan secara gratis tanpa kartu kredit. | AI menyarankan PythonAnywhere sebagai alternatif Render karena menyediakan paket Beginner gratis, mendukung aplikasi Python Flask, dan dapat digunakan tanpa kartu kredit. AI juga memberikan gambaran tahapan deployment menggunakan PythonAnywhere. | Kelompok mempertimbangkan rekomendasi tersebut dan memilih PythonAnywhere sebagai platform deployment. Selanjutnya, kelompok melakukan pendaftaran akun, konfigurasi aplikasi Flask, pengaturan WSGI, serta pengujian aplikasi secara mandiri hingga berhasil diakses melalui URL publik. |
