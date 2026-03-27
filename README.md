# GenPycode (v2.0.1) - Generator Laporan PKL 🚀

**GenPycode** adalah aplikasi web berbasis Flask yang dirancang untuk membantu siswa/siswi (khususnya SMK Taman Ilmu) dalam menyusun draf Laporan Praktik Kerja Lapangan (PKL) secara otomatis, rapi, dan sesuai standar.

## ✨ Fitur Utama
- **Otomasi Dokumen:** Mengubah data form langsung menjadi file Microsoft Word (`.docx`).
- **Simpan Otomatis:** Data tidak hilang jika tidak sengaja menekan tombol "Back" (menggunakan `sessionStorage`).
- **Mode Offline (PWA):** Dapat diinstal di HP dan tetap menampilkan panduan meski tanpa internet.
- **Anti-Error Word:** Algoritma cerdas untuk mendeteksi tag `{{key}}` yang terpisah secara internal oleh MS Word.
- **User Friendly:** Interface modern menggunakan React dan Tailwind CSS.

## 🛠️ Teknologi
- **Backend:** Python 3, Flask
- **Docx Engine:** `python-docx`
- **Frontend:** React, Tailwind CSS
- **Server:** Gunicorn

## 🚀 Cara Menjalankan (Local)

### 1. Persiapan
Pastikan Anda sudah menginstal Python 3 di perangkat Anda.

### 2. Instalasi
Clone repository ini atau download filenya, lalu buka terminal di folder tersebut dan jalankan:
```bash
pip install -r requirements.txt
```

### 3. Jalankan Aplikasi
```bash
python app.py
```
Buka browser dan akses ke: `http://localhost:8080`

## 📁 Struktur Penting
- `app.py`: Logika utama backend dan pengolahan dokumen.
- `default_Laporan.docx`: Template laporan standar yang akan diisi.
- `questions.json`: Daftar pertanyaan/input yang muncul di form.
- `assets/`: Folder berisi gambar dan video panduan.
- `templates/index.html`: Tampilan utama aplikasi.

## 📝 Lisensi & Disclaimer
Website ini dibangun untuk efisiensi waktu siswa. Pastikan untuk tetap memeriksa kembali isi laporan setelah diunduh sebelum dicetak. 

**Build with ❤️ by muridMales**
