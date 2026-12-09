# Jurnal Proses — Tugas 11

## Pemilihan skenario otomasi
- Skenario dipilih & alasan: kami memilih skenario Backup Otomatis Terjadwal. Skenario ini dipilih karena perusahaan membutuhkan salinan data penting agar data tetap tersedia apabila terjadi kehilangan atau kerusakan file. Proses backup dilakukan menggunakan rsync untuk menyalin file dari direktori sumber ke direktori tujuan, sedangkan cron digunakan untuk mengatur jadwal backup secara otomatis setiap satu menit. Dengan adanya sistem ini, proses pencadangan tidak perlu dilakukan secara manual dan setiap hasil backup disimpan dalam folder dengan penanda waktu (timestamp).

## Kendala saat build/run
- Terdapat kendala saat membangun dan menjalankan Docker container. Kendala pertama adalah Docker tidak dapat terhubung dengan Docker Engine karena Docker Desktop belum berjalan. Masalah ini diselesaikan dengan membuka Docker Desktop terlebih dahulu.
- Saat container pertama kali dijalankan, muncul error exec format error karena format file script belum sesuai untuk dijalankan di lingkungan Linux. Perbaikan dilakukan dengan mengubah format baris file menjadi LF. Setelah itu, muncul error RUN: command not found karena perintah khusus Dockerfile tidak sengaja dimasukkan ke dalam script Bash. Perintah tersebut kemudian dipindahkan ke Dockerfile. Selain itu, terjadi error Permission denied karena script backup belum memiliki izin eksekusi. Masalah ini diperbaiki dengan memberikan izin menggunakan perintah chmod +x.

## Bukti otomasi berjalan
- Container iaas-test berhasil dijalankan dengan status Up.
- Proses provisioning berhasil menyiapkan direktori sumber dan tujuan backup.
- Layanan cron berhasil diaktifkan dengan jadwal backup setiap satu menit.
- File dokumen-uji.txt berhasil dibuat di direktori /data/perusahaan.
- File berhasil disalin ke direktori /data/backup dan tersimpan dalam folder berdasarkan timestamp.
- Seluruh hasil pengujian didokumentasikan dalam screenshot di folder bukti/.

## Log Penggunaan AI (Level 2)

> Wajib diisi sesuai kebijakan Level 2 di [`../RUBRIK-UMUM.md`](../RUBRIK-UMUM.md). Tulis "Tidak memakai AI" pada baris pertama jika memang tidak dipakai. Hanya untuk brainstorming ide/outline — bukan untuk kode/analisis/teks akhir.

| Tanggal | Tool AI | Prompt yang diberikan | Ringkasan saran/ide AI | Bagaimana diolah jadi tulisan/kode sendiri |
|---|---|---|---|---|
| 8–9 Desember 2026 | ChatGPT | Meminta bantuan mengatasi error saat build dan menjalankan container Docker. | Memberikan penjelasan penyebab error Docker API, Dockerfile tidak ditemukan, exec format error, dan permission denied. | Saran digunakan untuk memperbaiki konfigurasi, format file, dan izin eksekusi, kemudian dilakukan pengujian ulang. |
