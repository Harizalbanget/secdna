# Panduan Instalasi SECDNA di Windows 11 (`x86_64`)

Panduan ini mencakup instalasi resmi **SECDNA** di Windows 11 (`64-bit / x86-64`), verifikasi integritas file melalui `Get-FileHash`, prasyarat WebView2, serta kebijakan keamanan terkait **Windows Defender SmartScreen**.

---

## 1. Persyaratan Sistem

- **Sistem Operasi:** Windows 11 (64-bit / `x86-64`). *(Prosesor Intel x86-64 atau AMD x86-64; Windows ARM64 belum didukung saat ini).*
- **Installer:** `SecDNA-v<versi>-windows-x64-setup.exe` (NSIS installer; membundel `secdna-desktop.exe`, `secdna-cli.exe`, dan `secdna-mcp.exe`).
- **Runtime WebView:** Microsoft Edge **WebView2 Evergreen Runtime** (installer otomatis mengambil melalui bootstrapper resmi Microsoft jika belum tersedia).
- **Status Evaluasi:** Build Windows telah tervalidasi penuh di lingkungan native Windows Server CI; pengujian penerimaan pengguna (*UAT*) di perangkat fisik Windows 11 desktop berlangsung melalui unduhan beta.

---

## 2. Unduh & Verifikasi Integritas (`SHA-256`)

1. Unduh file `SecDNA-v<versi>-windows-x64-setup.exe` dan `SHA256SUMS.txt` dari [**GitHub Releases `Harizalbanget/secdna`**](https://github.com/Harizalbanget/secdna/releases).
2. Buka **PowerShell** dan periksa checksum SHA-256 file installer:

```powershell
cd $HOME\Downloads
Get-FileHash .\SecDNA-v0.8.0-beta.1-windows-x64-setup.exe -Algorithm SHA256
Get-Content .\SHA256SUMS.txt
```

Pastikan string hash 64 karakter hex pada output `Get-FileHash` cocok persis dengan entri pada `SHA256SUMS.txt`.

> **Integritas vs Keaslian Penerbit:** Pencocokan `SHA-256` hanya memverifikasi bahwa berkas unduhan tidak rusak atau termodifikasi relatif terhadap manifest rilis pada halaman GitHub yang sama. Hash tersebut **bukan** sertifikat kriptografis keaslian penerbit maupun jaminan keamanan aplikasi.

---

## 3. Status Penandatanganan & Peringatan SmartScreen

- Build pratinjau/beta `SecDNA-v0.8.0-beta.1-windows-x64-setup.exe` didistribusikan **tanpa tanda tangan digital Authenticode**. Oleh karena itu, **Microsoft Defender SmartScreen** dan layanan reputasi Windows dapat menampilkan peringatan *unrecognized app / unknown publisher*.
- **Larangan Penonaktifan Proteksi OS:** Jangan pernah menonaktifkan **Microsoft Defender Antivirus**, **Windows Defender SmartScreen**, atau kontrol keamanan endpoint. Melewati peringatan SmartScreen pada biner tanpa tanda tangan digital tidak boleh dianggap aman secara otomatis — lakukan evaluasi beta hanya pada lingkungan uji atau perangkat yang telah disetujui kebijakan keamanan Anda/organisasi Anda.

---

## 4. Memasang & Mengaktifkan CLI/MCP (`secdna-cli.exe` / `secdna-mcp.exe`)

1. Jalankan `SecDNA-v<versi>-windows-x64-setup.exe` di akun pengguna standar sesuai kebijakan keamanan perangkat Anda.
2. Setelah SECDNA Desktop terbuka, buka tab **Developer** -> klik **Pasang CLI/MCP ke PATH & Daftarkan Antigravity**.
   - Binary akan disalin/ditautkan secara aman ke `%LOCALAPPDATA%\SECDNA\bin` dan ditambahkan ke **User `Path`** (tanpa hak Administrator dan tanpa menyentuh `System Path`), serta didaftarkan ke `%USERPROFILE%\.gemini\antigravity\mcp_config.json`.
3. Buka jendela PowerShell baru dan muat ulang MCP di Antigravity.
4. Untuk mencabut integrasi secara bersih (menjaga seluruh entri `Path` pengguna lainnya tetap utuh): klik **Hapus Integrasi CLI/MCP** di tab Developer atau jalankan `secdna-cli.exe uninstall-mcp --yes`.

---

## 5. Menghapus Instalasi (Uninstall)

1. *(Opsional)* Jalankan `secdna-cli.exe uninstall-mcp --yes` untuk membersihkan entri User `Path` dan `mcp_config.json`.
2. Hapus aplikasi melalui **Windows Settings -> Apps -> Installed apps -> SECDNA -> Uninstall**.
