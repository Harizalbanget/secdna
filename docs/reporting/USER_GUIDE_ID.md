# Panduan Pengguna: Ekspor Laporan Hasil Pemeriksaan Kerentanan (SECDNA)

## Ringkasan
Fitur **Vulnerability Assessment Report Generator** membantu pengembang, perusahaan perangkat lunak, dan pengelola aplikasi menghasilkan dokumentasi hasil pemeriksaan kerentanan berformat **PDF A4 profesional** secara **100% lokal (offline-first)** tanpa mengirim kode sumber atau temuan keluar dari Mac Anda.

## Cara Menggunakan (Desktop SECDNA)
1. Buka tab **Ekspor Laporan** (`Reports`) di bilah sisi kiri.
2. Pilih tab **Laporan Hasil Pemeriksaan Kerentanan (PDF)**.
3. Pilih sesi pemindaian yang sudah selesai (atau gabungan seluruh target).
4. Pilih **Bahasa Laporan**:
   - **Bahasa Indonesia (.pdf)**
   - **English (.pdf)**
   - **Kedua Bahasa** — menghasilkan 2 dokumen PDF terpisah dengan *snapshot* dan ID laporan identik.
5. Pilih **Profil Pemeriksaan** (*Aplikasi Umum*, *Aplikasi Web*, *API*, *Aplikasi Mobile*, atau *Aplikasi SPBE*) serta **Klasifikasi Dokumen** (bawaan: *RAHASIA / Confidential*).
6. Isi metadata opsional (nama organisasi, versi aplikasi, nomor referensi, *commit* Git).
7. Atur opsi bukti tersanitasi atau kata sandi PDF opsional (**AES-256**).
8. Klik **Pilih Lokasi & Buat PDF A4**. Setelah selesai, verifikasi integritas melalui berkas pendamping `.sha256` dengan perintah:
   ```bash
   shasum -a 256 -c <nama-file>.pdf.sha256
   ```

## Catatan Penting
- Dokumen ini merupakan bahan identifikasi dan dokumentasi teknis, bukan sertifikat keamanan atau laporan audit resmi BSSN/ISO.
- Laporan ini sengaja tidak berisi petunjuk remediasi atau perubahan kode agar fokus sebagai bukti teknis yang dapat divalidasi oleh tenaga ahli keamanan siber profesional.
