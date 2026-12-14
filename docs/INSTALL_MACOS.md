# Panduan Instalasi SECDNA di macOS (`Apple Silicon ARM64` & `Intel x86_64`)

Panduan ini menjelaskan pemasangan resmi **SECDNA** di macOS, verifikasi integritas file melalui `SHA-256`, serta mekanisme persetujuan per-aplikasi resmi macOS untuk build pratinjau/beta yang belum dinotarisasi Apple.

---

## 1. Persyaratan Sistem & Pemilihan Installer

Pilih installer yang sesuai dengan prosesor Mac Anda:

| Arsitektur Mac | File Installer (`v0.8.0-beta.1+`) | Target OS | Status Dukungan & Catatan Keamanan |
|---|---|---|---|
| **Apple Silicon (`aarch64`)** — M1, M2, M3, M4+ | `SecDNA-v<versi>-macos-apple-silicon-arm64.dmg` | `macOS 12.0+` *(disarankan macOS 13/14/15+)* | Rilis native ARM64; membundel `secdna-desktop`, `secdna-cli`, dan `secdna-mcp`. |
| **Intel Mac (`x86_64`)** — Core i5/i7/i9 | `SecDNA-v<versi>-macos-intel-x64.dmg` | `macOS 12.0+` | Kompatibilitas fisik telah teruji pada MacBook Air Intel Core i5 (**macOS Monterey `12.7.6`**). *Peringatan: macOS Monterey (`12.x`) sudah melewati akhir dukungan pembaruan keamanan Apple (vendor EOL); untuk audit keamanan produksi gunakan OS yang masih didukung penuh oleh Apple.* |

- **Browser Opsional (untuk F12 CDP):** Google Chrome, Brave, atau Microsoft Edge terpasang di `/Applications`.

---

## 2. Unduh & Verifikasi Integritas (`SHA-256`)

1. Unduh file `.dmg` sesuai arsitektur Mac Anda beserta `SHA256SUMS.txt` dari [**GitHub Releases `Harizalbanget/secdna`**](https://github.com/Harizalbanget/secdna/releases).
2. Verifikasi checksum di Terminal:

```bash
cd ~/Downloads
shasum -a 256 -c SHA256SUMS.txt --ignore-missing
```

Pastikan output menampilkan **`OK`**.

> **Penting (Integritas Unduhan vs Keaslian Penerbit):** Pemeriksaan `SHA-256` terhadap `SHA256SUMS.txt` memastikan file yang Anda unduh utuh sesuai manifest rilis tersebut, **bukan** bukti kriptografis identitas penerbit resmi seperti sertifikat berbayar *Apple Developer ID + Apple Notarization*.

---

## 3. Memasang & Membuka Aplikasi Secara Resmi

1. Buka file `.dmg` hasil unduhan lalu seret ikon **SECDNA** ke folder `/Applications`.
2. Klik kanan disk installer **SECDNA** di Desktop/Finder dan pilih **Eject**.
3. Karena build pratinjau/beta saat ini belum memiliki sertifikat berbayar *Apple Developer ID / Notarization*, macOS akan menampilkan peringatan pengembang tak dikenal saat peluncuran pertama. Gunakan alur resmi per-aplikasi dari macOS:
   - Buka `/Applications` di Finder, klik kanan (**Control-klik**) `SECDNA.app` -> pilih **Open** -> klik **Open**; **atau**
   - Setelah percobaan buka pertama diblokir, buka **System Settings / System Preferences -> Privacy & Security** -> di sebelah pemberitahuan `SECDNA.app was blocked...` klik **Open Anyway** (hanya setelah Anda memastikan kesesuaian hash & izin keamanan perangkat/organisasi Anda).

> **Larangan Pelemahan Keamanan OS:** Jangan menonaktifkan **Gatekeeper** secara global dan jangan menjalankan penghapusan atribut karantina rekursif (`xattr -cr`) sebagai langkah instalasi standar. Untuk lingkungan terkelola (*enterprise*), gunakan kebijakan MDM resmi atau kompilasi internal yang ditandatangani *Developer ID*.

---

## 4. Mengaktifkan `secdna-cli` & MCP Antigravity (Bundled, Tanpa Download Terpisah)

Mulai `v0.8.0-beta.1+`, binary `secdna-cli` dan `secdna-mcp` **sudah terpasang langsung** di dalam `SECDNA.app/Contents/MacOS/`.

1. Buka aplikasi **SECDNA** -> masuk ke tab **Developer**.
2. Klik tombol **Pasang CLI/MCP ke PATH & Daftarkan Antigravity** (hanya menulis ke direktori milik pengguna `~/.local/bin` dan `~/.gemini/antigravity/mcp_config.json` dengan backup `.bak` — **tidak memerlukan `sudo`** dan tidak mengubah `/usr/local/bin`).
3. Buka jendela Terminal baru dan muat ulang (*reload*) koneksi MCP di Antigravity.
4. Untuk mencabut kembali integrasi kapan saja tanpa menghapus database audit maupun laporan PDF, klik **Hapus Integrasi CLI/MCP** di tab Developer atau jalankan:
   ```bash
   secdna-cli uninstall-mcp --yes
   ```

---

## 5. Menghapus Instalasi (Uninstall)

1. *(Opsional)* Cabut tautan CLI/MCP terlebih dahulu lewat `secdna-cli uninstall-mcp --yes` atau tombol di tab Developer.
2. Tutup SECDNA, lalu pindahkan `/Applications/SECDNA.app` ke **Trash**.
3. *(Opsional)* Hapus data riwayat SQLite lokal di `~/Library/Application Support/app.secdna.desktop`.
