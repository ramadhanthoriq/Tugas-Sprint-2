# Sistem Rekap Laporan Organisasi / UKM (Sprint 2)

Aplikasi web interaktif berbasis Streamlit untuk merekap teks laporan kegiatan organisasi atau UKM menjadi ringkasan eksekutif terstruktur (Kegiatan/Divisi, Progres Utama, Status Kendala, dan Tindak Lanjut) menggunakan Gemini API.

## Arsitektur & Pemisahan Modul
- core.py: Logika inti pemrosesan AI (rekap_laporan(teks: str) -> dict), system prompt, dan pemanggilan Gemini API (gemini-3.5-flash-lite). Tidak mengimpor streamlit agar tetap bisa diuji terpisah lewat terminal.
- app.py: Antarmuka web Streamlit ramah pengguna awam. Mengimpor fungsi rekap_laporan dari core.py tanpa menduplikasi prompt atau logika HTTP API.
- requirements.txt: Daftar dependensi Python yang dibutuhkan proyek.
- .env: Menyimpan GEMINI_API_KEY secara lokal (tidak boleh di-commit ke Git atau dibagikan).

## Prasyarat
- Python 3.10+ sudah ter-install.
  - Saat menginstal dari python.org, pastikan mencentang "Add python.exe to PATH".
  - Alternatif cepat di Windows: install Python lewat Microsoft Store.
- API Key Gemini dari Google AI Studio (aistudio.google.com -> Get API key).

## Cara Menjalankan Proyek (Lokal)

1. Clone atau extract proyek, lalu buka foldernya di VS Code dan buka Terminal (pastikan lokasi terminal sejajar dengan file app.py dan core.py).

2. Buat dan aktifkan virtual environment (.venv):
   - Windows (PowerShell):
     python -m venv .venv
     .venv\Scripts\activate
   - macOS / Linux:
     python3 -m venv .venv
     source .venv/bin/activate

   Catatan: Jika folder .venv ikut terbawa dari laptop lain dan muncul error path tidak ditemukan, hapus dulu lalu buat ulang:
   deactivate
   Remove-Item -Recurse -Force .venv
   python -m venv .venv
   .venv\Scripts\activate

3. Instal dependensi:
   pip install -r requirements.txt

4. Konfigurasi file .env:
   Buat file baru bernama .env di folder yang sama dengan app.py (atau salin dari .env.example), lalu isi:
   GEMINI_API_KEY=isi_api_key_gemini_kamu_di_sini
   (Jangan gunakan tanda kutip atau spasi di sekitar tanda =.)

5. Uji logika inti lewat terminal (Sprint 1):
   python core.py
   Ketik teks laporan untuk menguji output JSON, atau ketik keluar untuk selesai.

6. Jalankan antarmuka web Streamlit (Sprint 2):
   python -m streamlit run app.py
   Browser akan terbuka otomatis di http://localhost:8501.

## Fitur Utama & Alur Pengujian
- T-1 (Empty State): Halaman awal menampilkan deskripsi aplikasi, petunjuk di sidebar, area input, dan tombol aksi tanpa error.
- T-2 (Input Kosong): Klik Rekap Laporan saat kotak teks kosong akan menampilkan peringatan st.warning tanpa memanggil API.
- T-3 (Kasus Normal): Gunakan tombol Contoh: Ada Kendala di sidebar lalu klik Rekap Laporan untuk melihat ringkasan eksekutif, badge status kendala, pengingat verifikasi pengurus inti (Human-in-the-Loop), dan expander Lihat data teknis (JSON).
- T-4 (Data Tidak Lengkap): Informasi yang tidak disebutkan dalam laporan akan ditampilkan rapi sebagai "Tidak Diketahui".
- T-5 (Gagal Koneksi / Error): Jika koneksi internet atau API gagal, sistem menampilkan pesan st.error ramah tanpa traceback Python.

## Catatan Keamanan
- Pastikan file .env dan folder .venv/ selalu ada di dalam .gitignore sebelum melakukan git push.
- Jika ingin membagikan proyek lewat ZIP, jangan sertakan folder .venv/, __pycache__/, dan file .env.

## Troubleshooting Singkat
- streamlit not recognized: Jalankan dengan perintah "python -m streamlit run app.py".
