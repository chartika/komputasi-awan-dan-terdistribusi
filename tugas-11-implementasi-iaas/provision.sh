#!/bin/bash
# Tugas 11 - Script Otomasi Perusahaan
# Skenario: Backup Otomatis Terjadwal

set -euo pipefail

LOG_FILE="/opt/provision/provision.log"
SOURCE_DIR="/data/perusahaan"
BACKUP_DIR="/data/backup"
BACKUP_SCRIPT="/usr/local/bin/backup-job.sh"
CRON_FILE="/etc/cron.d/backup-job"

# Fungsi untuk mencatat aktivitas
log() {
    echo "$(date '+%Y-%m-%d %H:%M:%S') - $1" | tee -a "$LOG_FILE"
}

log "Provisioning dimulai - simulasi VM baru menyala"

# Membuat direktori sumber dan tujuan backup
mkdir -p "$SOURCE_DIR" "$BACKUP_DIR"

log "Direktori sumber dan backup berhasil disiapkan"

# Membuat script untuk menjalankan proses backup
cat > "$BACKUP_SCRIPT" <<'EOF'
#!/bin/bash

set -u

SOURCE_DIR="/data/perusahaan"
BACKUP_DIR="/data/backup"
LOG_FILE="/opt/provision/provision.log"

# Membuat folder backup berdasarkan waktu
TIMESTAMP="$(date '+%Y%m%d-%H%M%S')"
DEST_DIR="${BACKUP_DIR}/backup-${TIMESTAMP}"

mkdir -p "$DEST_DIR"

echo "$(date '+%Y-%m-%d %H:%M:%S') - Backup dimulai" >> "$LOG_FILE"

# Menyalin file menggunakan rsync
if /usr/bin/rsync -av "$SOURCE_DIR/" "$DEST_DIR/" >> "$LOG_FILE" 2>&1; then
    echo "$(date '+%Y-%m-%d %H:%M:%S') - Backup berhasil disimpan di $DEST_DIR" >> "$LOG_FILE"
else
    STATUS=$?
    echo "$(date '+%Y-%m-%d %H:%M:%S') - Backup gagal dengan kode $STATUS" >> "$LOG_FILE"
    exit "$STATUS"
fi
EOF

# Memberikan izin eksekusi pada script backup
chmod 755 "$BACKUP_SCRIPT"
log "Script backup berhasil dibuat"

# Membuat jadwal backup setiap satu menit
echo "* * * * * root $BACKUP_SCRIPT" > "$CRON_FILE"

# Mengatur izin file cron
chmod 0644 "$CRON_FILE"

log "Jadwal backup otomatis berhasil dibuat"

# Mengaktifkan layanan cron
cron

log "Layanan cron berhasil dijalankan"

# Melakukan backup pertama saat provisioning
"$BACKUP_SCRIPT"

log "Provisioning selesai - backup otomatis telah aktif"

# Menjaga container tetap berjalan
tail -f /dev/null
