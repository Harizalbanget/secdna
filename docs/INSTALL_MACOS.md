# Panduan Instalasi SECDNA di macOS (Apple Silicon)

Panduan ini mencakup cara instalasi resmi **SECDNA**, verifikasi keaslian file unduhan, serta langkah aman melewati peringatan Gatekeeper untuk aplikasi yang belum dinotarisasi Apple.

## 1. Persyaratan Sistem

- **Chip:** Apple Silicon (`aarch64` — MacBook / Mac M1, M2, M3, atau M4). *Tidak mendukung Mac Intel (`x86_64`).*
- **OS:** macOS 13 Ventura, macOS 14 Sonoma, macOS 15 Sequoia, atau lebih baru.
- **Browser (Disarankan):** Google Chrome, Brave, atau Microsoft Edge terpasang di `/Applications` untuk menjalankan inspeksi F12 CDP dan QA otomatis.

---

## 2. Unduh & Verifikasi Checksum SHA-256

1. Unduh file `SECDNA_x.x.x_aarch64.dmg` dan `SHA256SUMS.txt` dari halaman **GitHub Releases**.
2. Buka **Terminal** dan verifikasi keaslian file sebelum dipasang:

```bash
cd ~/Downloads
shasum -a 256 -c SHA256SUMS.txt --ignore-missing
```

Pastikan status file menampilkan **`OK`** sebelum melanjutkan.

---

## 3. Memasang & Memperbarui Aplikasi ke Applications

1. Klik ganda file `SECDNA_x.x.x_aarch64.dmg`.
2. Seret ikon **SECDNA** ke folder **Applications** (timpa jika memperbarui dari versi sebelumnya).
3. Klik kanan disk installer **SECDNA** di Finder/Desktop lalu pilih **Eject**.

> **Pembaruan Otomatis Terverifikasi (Mulai `v0.4.0`+):** Saat rilis `.dmg` baru tersedia di GitHub Releases `Harizalbanget/secdna`, aplikasi Desktop otomatis menampilkan banner pembaruan dan mengunduh file `.dmg` baru ke `~/Downloads/` **hanya setelah checksum `SHA-256` terverifikasi cocok dengan `SHA256SUMS.txt`**. Klik **Buka Installer (.dmg)** untuk memasangnya. (Pengguna `v0.1.0` / `v0.3.0` perlu memasang `v0.4.0` sekali terlebih dahulu agar fitur pembaruan otomatis aktif).

---

## 4. Cara Melewati Peringatan Gatekeeper macOS (Aplikasi Non-Resmi)

Karena SECDNA didistribusikan secara mandiri tanpa sertifikat berbayar *Apple Developer Notarization*, macOS menambahkan atribut *quarantine* pada file yang diunduh dari internet.

### Skenario A: Muncul pesan *"Apple could not verify SECDNA..."*
1. Buka **SECDNA** sekali dari folder **Applications**, lalu klik **Done** atau **OK** saat peringatan muncul.
2. Buka **System Settings → Privacy & Security**, lalu gulir ke bagian **Security**.
3. Di sebelah pesan *"SECDNA was blocked to protect your Mac"*, klik **Open Anyway**.
4. Masukkan password MacBook atau gunakan **Touch ID**, lalu klik **Open**.

### Skenario B: Muncul pesan *"SECDNA is damaged and can't be opened"*
Pada MacBook Apple Silicon, pesan *"damaged"* hampir selalu disebabkan oleh atribut *quarantine* macOS pada aplikasi *unsigned*, bukan karena file rusak.

1. Buka **Terminal** dan hapus atribut *quarantine*:
```bash
xattr -cr /Applications/SECDNA.app
```
2. Jika aplikasi masih belum mau terbuka, terapkan tanda tangan lokal (*ad-hoc*):
```bash
codesign --force --deep --sign - /Applications/SECDNA.app
```
3. Buka kembali **SECDNA** dari folder **Applications**.

---

## 5. Mengaktifkan Izin Akses Folder (TCC macOS)

Saat menjalankan **White-Box Audit** ke folder proyek lokal (misalnya di `Documents`, `Desktop`, atau `Downloads`), macOS akan meminta izin akses folder:
- Klik **Allow** saat dialog muncul.
- Jika sempat terklik *Don't Allow*, aktifkan manual di **System Settings → Privacy & Security → Files & Folders → SECDNA**.

---

## 6. Menyiapkan Binary Tambahan (`secdna-mcp` & `secdna-cli`)

Jika Anda juga mengunduh binary `secdna-mcp` atau `secdna-cli`, pindahkan ke direktori pilihan (misalnya `~/bin` atau `/usr/local/bin`) lalu aktifkan izin eksekusi:

```bash
chmod +x secdna-mcp secdna-cli
xattr -dr com.apple.quarantine secdna-mcp secdna-cli
./secdna-cli --help
```

---

## 7. Menghapus Instalasi (Uninstall)

1. Tutup aplikasi SECDNA, lalu pindahkan `/Applications/SECDNA.app` ke **Trash**.
2. *(Opsional)* Hapus database riwayat audit lokal di:
```bash
rm -rf ~/Library/Application\ Support/app.secdna.desktop
```
