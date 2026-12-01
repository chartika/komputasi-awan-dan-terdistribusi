# Jurnal Proses — Tugas 9

## Diskusi deployment model
- Opsi yang dipertimbangkan dan kenapa akhirnya memilih salah satu: Dalam pengerjaan tugas ini, kelompok kami mempertimbangkan Private Cloud, Public Cloud, Hybrid Cloud, dan Community Cloud. Private Cloud mempunyai kelebihan dalam hal kontrol infrastruktur, tetapi jika setiap instansi harus mengelola server sendiri akan membutuhkan biaya dan pengelolaan yang lebih besar. Public Cloud mempunyai skalabilitas yang baik, tetapi kurang sesuai jika seluruh data kependudukan harus berada dalam infrastruktur yang tidak dikendalikan pemerintah. Hybrid Cloud memberikan fleksibilitas, tetapi membutuhkan pengamanan dan pengelolaan integrasi yang lebih kompleks. Setelah membandingkan beberapa pilihan tersebut, kami memilih Government Community Cloud karena dapat digunakan bersama oleh berbagai instansi pemerintah dengan pengelolaan dan kebijakan keamanan yang terpusat.


## Diskusi service model per komponen
Dalam diskusi, kami juga mempertimbangkan bahwa penggunaan Government Community Cloud secara bersama tidak boleh membuat seluruh instansi memiliki akses bebas terhadap data kependudukan. Setiap instansi harus mendapatkan hak akses sesuai dengan kebutuhan masing-masing. Contohnya, instansi bank cukup mendapatkan akses untuk melakukan verifikasi NIK tanpa harus melihat data biometrik penduduk.

Kami juga membahas bahwa setiap service model memiliki pembagian tanggung jawab yang berbeda. Pada IaaS, pengelolaan database dan sistem operasi masih membutuhkan perhatian dari pihak pemerintah. Pada PaaS, pengelolaan lebih berfokus pada aplikasi dan data yang digunakan. Sedangkan pada SaaS, aplikasi sudah disediakan oleh penyedia layanan sehingga administrator lebih berfokus pada pengaturan pengguna dan hak akses.

Pertimbangan ini menjadi bagian penting dalam pemilihan model cloud agar penggunaan infrastruktur bersama tetap memperhatikan keamanan dan tanggung jawab pengelolaan data

## Diskusi Risiko dan Mitigasi 
Kami mengidentifikasi beberapa risiko yang dapat terjadi, yaitu kebocoran data akibat penyalahgunaan hak akses, server overload ketika terjadi lonjakan permintaan, gangguan pusat data, dan penyalahgunaan API untuk mengambil data secara massal. Untuk mengurangi risiko tersebut, kami mengusulkan penggunaan kontrol akses, enkripsi, MFA, autoscaling, load balancing, rate limiting, audit log, backup, dan Disaster Recovery Center.

Selain mengidentifikasi risiko, kami juga mempertimbangkan bahwa setiap risiko membutuhkan penanganan yang berbeda sesuai dengan dampaknya terhadap sistem. Risiko kebocoran data dan penyalahgunaan API menjadi perhatian utama karena berkaitan langsung dengan keamanan informasi penduduk. Sementara itu, risiko server overload dan gangguan pusat data lebih berhubungan dengan ketersediaan layanan. Oleh karena itu, mitigasi tidak hanya berfokus pada keamanan data, tetapi juga pada kesiapan sistem dalam menghadapi gangguan dan lonjakan akses. Pengujian keamanan, pemantauan sistem secara berkala, serta evaluasi backup dan pemulihan data juga diperlukan agar langkah mitigasi dapat berjalan dengan baik.


## Log Penggunaan AI (Level 2)

> Wajib diisi sesuai kebijakan Level 2 di [`../RUBRIK-UMUM.md`](../RUBRIK-UMUM.md). Tulis "Tidak memakai AI" pada baris pertama jika memang tidak dipakai. Hanya untuk brainstorming ide/outline — bukan untuk kode/analisis/teks akhir.

| Tanggal | Tool AI | Prompt yang diberikan | Ringkasan saran/ide AI | Bagaimana diolah jadi tulisan/kode sendiri |
|23 November 2026|ChatGpt|Berikan saya pemahaman tentang studi kasus yang didapatkan dan Mencari gambaran deployment model yang cocok untuk sistem data kependudukan.|Ai menyarankan hybrid namun dari penjelasan dari setiap model deployment kami sepakat memakai Gonverentment Community Cloud |Kami menulis sendiri dengan pemahaman dan juga bukti terkait agar menguatkan teori kami|
| ... | ... | ... | ... | ... |
