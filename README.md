
# KTI Assistant | MK55

Asisten Cerdas Pedoman Penulisan Karya Tulis Ilmiah
UIN Alauddin Makassar — Edisi Desember 2023.

## Identitas Kelompok

- Kelompok: 9
- Kelas: B
- Program Studi: Sistem Informasi
- Universitas: UIN Alauddin Makassar

| Nama | NIM |
|---|---|
| Dirgahayu | 60900124029 |
| Maiziadah Naura A. | Lengkapi NIM |

## Deskripsi Proyek

KTI Assistant merupakan aplikasi chatbot berbasis
Artificial Intelligence (AI) yang dikembangkan untuk
membantu mahasiswa memahami pedoman penulisan karya
tulis ilmiah UIN Alauddin Makassar edisi 2023.

Aplikasi menerapkan pendekatan Retrieval-Augmented
Generation (RAG) dengan menggabungkan pencarian
dokumen dan model generatif Google Gemini.

Jawaban diberikan berdasarkan sumber yang ditemukan
dalam dokumen pedoman KTI, disertai informasi halaman
cetak dan halaman PDF untuk memudahkan verifikasi.

## Akses Aplikasi

- Live Demo:
  https://kti-assistant-mk55.streamlit.app

- GitHub Repository:
  https://github.com/dirgahayuxis-tech/kti-assistant-mk55

## Fitur Utama

- Chatbot tanya jawab pedoman KTI.
- Integrasi Google Gemini API.
- Pencarian dokumen menggunakan TF-IDF.
- Penyimpanan vektor menggunakan ChromaDB.
- Pendekatan Retrieval-Augmented Generation (RAG).
- Referensi halaman sumber jawaban.
- Mode lokal tanpa Gemini.
- Fallback ketika Gemini API mengalami gangguan.
- Penyaringan pertanyaan di luar topik KTI.
- Riwayat percakapan selama sesi berlangsung.
- Antarmuka berbasis Streamlit.

## Teknologi yang Digunakan

| Teknologi | Fungsi |
|---|---|
| Python | Bahasa pemrograman utama |
| Streamlit | Antarmuka aplikasi web |
| Google Gemini API | Generasi jawaban berbasis AI |
| Gemini 3.1 Flash Lite | Model generatif |
| ChromaDB | Penyimpanan dan pencarian vektor |
| LangChain Text Splitters | Pemecahan teks dokumen |
| Scikit-learn | Pembentukan vektor TF-IDF |
| PyMuPDF | Ekstraksi teks PDF |
| GitHub | Version control dan repositori |
| Streamlit Community Cloud | Deployment aplikasi |
| Python-dotenv | Konfigurasi environment variable |

## Arsitektur Sistem

```mermaid
flowchart TD
    A[Pengguna] --> B[Streamlit Interface]
    B --> C[Preprocessing dan Validasi]
    C --> D[TF-IDF Vectorization]
    D --> E[ChromaDB Retrieval]
    E --> F[Konteks Pedoman KTI]
    F --> G{Mode Gemini Aktif?}
    G -->|Ya| H[Google Gemini API]
    G -->|Tidak| I[Jawaban Lokal]
    H -->|Berhasil| J[Jawaban dan Sumber]
    H -->|Gagal| I
    I --> J
    J --> A
```

## Sumber Data

Sumber utama aplikasi adalah Pedoman Penulisan
Karya Tulis Ilmiah UIN Alauddin Makassar,
cetakan Desember 2023.

Cakupan dokumen:

- Bab I sampai Bab VI.
- Halaman cetak 1–58.
- Halaman PDF 12–69.
- Ringkasan topik terkurasi.

Lampiran dokumen tidak termasuk dalam indeks pencarian.

Aplikasi menggunakan pemeriksaan SHA-256 untuk
memastikan kesesuaian dokumen dan nomor halaman.

## Struktur Proyek

```text
kti-assistant-mk55/
├── app.py
├── mesin.py
├── topik.txt
├── requirements.txt
├── README.md
├── .env.example
├── .gitignore
├── uji.py
├── awal.csv
├── hasil.csv
└── data/
    └── pedoman.pdf
```

## Instalasi Lokal

Pastikan Python telah terpasang pada komputer.
Deployment aplikasi menggunakan Python 3.11.

Clone repositori:

```bash
git clone https://github.com/dirgahayuxis-tech/kti-assistant-mk55.git
cd kti-assistant-mk55
```

Buat virtual environment:

```bash
python -m venv .venv
```

Aktifkan virtual environment pada Windows CMD:

```bash
.venv\Scripts\activate.bat
```

Instal dependensi:

```bash
python -m pip install -r requirements.txt
```

Pastikan dokumen pedoman yang sesuai tersedia pada
data/pedoman.pdf dan pengguna memiliki izin penggunaan.

Jalankan aplikasi:

```bash
python -m streamlit run app.py
```

Buka aplikasi melalui:

http://localhost:8501

## Konfigurasi Google Gemini API

Buat API key melalui Google AI Studio:

https://aistudio.google.com/api-keys

Untuk penggunaan lokal, salin file .env.example
menjadi .env dan isi konfigurasi berikut:

```env
GEMINI_API_KEY=YOUR_API_KEY
GEMINI_MODEL=gemini-3.1-flash-lite
```

Untuk deployment Streamlit Community Cloud,
masukkan konfigurasi pada menu Secrets:

```toml
GEMINI_API_KEY = "YOUR_API_KEY"
GEMINI_MODEL = "gemini-3.1-flash-lite"
```

Jangan mengunggah API key asli ke GitHub.

## Deployment

Aplikasi telah berhasil dijalankan melalui
Streamlit Community Cloud dengan konfigurasi:

- Branch: main
- Main file: app.py
- Python: 3.11
- Model: gemini-3.1-flash-lite
- Platform: Streamlit Community Cloud

Integrasi Gemini telah berhasil diuji melalui
aplikasi yang telah di-deploy.

## Hasil Pengujian Fungsional

| Skenario Pengujian | Hasil Observasi |
|---|---|
| Aplikasi berjalan di Streamlit Cloud | Berhasil |
| Integrasi Google Gemini API | Berhasil |
| Pertanyaan margin teks Latin | Jawaban ditampilkan |
| Pertanyaan komponen Bab I | Jawaban ditampilkan |
| Pertanyaan panjang abstrak | Jawaban ditampilkan |
| Pertanyaan minimal halaman skripsi | Jawaban ditampilkan |
| Pertanyaan kutipan langsung | Jawaban ditampilkan |
| Pertanyaan ketentuan judul bab | Jawaban ditampilkan |
| Penolakan pertanyaan di luar topik | Berhasil pada contoh uji |
| Referensi halaman sumber | Ditampilkan |
| Fallback ke mode lokal | Berhasil saat API gagal |
| Pertanyaan ukuran heading | Bukti belum mencukupi |

Pengujian tersebut merupakan pengujian fungsional
berdasarkan skenario yang telah dicoba, bukan
pengukuran akurasi keseluruhan sistem.

Kesesuaian setiap jawaban tetap perlu diperiksa
terhadap dokumen pedoman asli.

## Pengujian Lokal

Jalankan:

```bash
python uji.py
```

File awal.csv menyimpan hasil pengujian awal.
File hasil.csv menyimpan hasil pengujian terbaru
setelah skrip pengujian dijalankan.

Pengujian lokal mengukur kecocokan halaman dan
kata kunci pada set pengembangan, bukan validasi
independen atau pengukuran akurasi Gemini.

## Keamanan dan Privasi

- API key disimpan melalui environment variable
  atau Streamlit Secrets.
- API key tidak boleh dipublikasikan.
- Pertanyaan dan konteks terpilih dikirim ke Google
  apabila mode Gemini diaktifkan.
- Pengguna tidak disarankan memasukkan data pribadi.
- Aplikasi tidak menggunakan autentikasi pengguna.
- Penggunaan Gemini dapat dikenakan batas kuota
  atau biaya sesuai ketentuan penyedia API.

## Keterbatasan Sistem

- Jawaban terbatas pada dokumen yang diindeks.
- Sistem belum memahami konteks percakapan lanjutan
  secara otomatis.
- Tidak semua variasi pertanyaan dapat dijawab.
- Lampiran pedoman belum diindeks.
- Kualitas jawaban bergantung pada relevansi
  konteks yang ditemukan.
- Ketersediaan Gemini bergantung pada API dan kuota.
- Jawaban AI tetap membutuhkan verifikasi pengguna.

## Hak Penggunaan Dokumen

Pedoman KTI merupakan dokumen milik institusi
penerbit terkait. Penggunaan dan distribusi dokumen
harus mengikuti ketentuan pemegang hak.

Pastikan izin distribusi sebelum menyediakan PDF
melalui repositori atau aplikasi publik.

## Kesimpulan

KTI Assistant merupakan implementasi chatbot
berbasis RAG untuk membantu mahasiswa mengakses
informasi pedoman penulisan karya tulis ilmiah.

Sistem menggabungkan pencarian dokumen, ChromaDB,
TF-IDF, dan Google Gemini untuk menghasilkan
jawaban berdasarkan konteks sumber.

Proyek ini dikembangkan untuk memenuhi tugas
akademik MK55.

---

Dikembangkan oleh Kelompok 9 — Kelas B
Sistem Informasi
UIN Alauddin Makassar
2026
