# KTI Assistant | MK55

Asisten Pedoman Penulisan Karya Tulis Ilmiah UIN Alauddin Makassar, cetakan Desember 2023. Mode lokal memakai pencarian dan ringkasan kurasi atau petikan. Mode RAG generatif opsional memakai Gemini. Tidak ada autentikasi pengguna.

## Windows
Ekstrak seluruh ZIP. Pasang Python 3.12 64-bit dengan Python Launcher, lalu klik dua kali MULAI.bat. Internet dibutuhkan saat instalasi. Buka http://localhost:8501 bila peramban tidak terbuka. Biarkan terminal tetap terbuka. Ctrl+C untuk berhenti.

## Instalasi manual
Dari folder yang berisi app.py, buat lingkungan Python 3.12 dengan `python -m venv .venv`. Aktifkan dengan `.venv\Scripts\activate.bat` di CMD atau `source .venv/bin/activate` di Linux/macOS.

```sh
python -m pip install -r requirements.txt
python -m streamlit run app.py
```

Di terminal kedua dengan lingkungan yang sama, jalankan `python uji.py` untuk memperbarui hasil.csv. awal.csv menyimpan pengujian sebelum filter istilah asing. Untuk mereplikasi versi awal, nonaktifkan blok dari komentar “Tolak pertanyaan” hingga sebelum v=self.vec.transform di salinan mesin.py. Angka 0 berarti tanpa sumber. Waktu hanya meliputi pemanggilan Mesin.ask sesudah indeks dibuat.

## Arsitektur
PyMuPDF membaca halaman PDF 12–69 (Bab I–VI). LangChain memecah teks per halaman. ChromaDB menyimpan vektor TF-IDF lokal sementara. topik.txt menambah 21 ringkasan berformat nomor PDF, istilah, jawaban. mesin.py memilih satu sumber dari delapan kandidat. app.py menampilkan jawaban dan sumber, serta menyimpan maksimal 20 pertanyaan per sesi. Tidak ada pemahaman otomatis terhadap pertanyaan lanjutan. Gunakan satu topik per pertanyaan.

## Gemini opsional
Salin .env.example ke .env. Isi GEMINI_API_KEY dan GEMINI_MODEL dengan kunci pribadi dan ID model teks yang tersedia di akun Anda (tanpa awalan models/). Jalankan ulang, aktifkan sakelar Gemini. Pertanyaan dan konteks terpilih dikirim ke Google, biaya atau kuota bisa berlaku. Jika permintaan gagal, aplikasi kembali ke mode lokal. Periksa label jawaban dan halaman asli. Integrasi daring belum diuji. Jangan unggah kunci atau data pribadi.

## Publikasi
Paket lokal menyertakan PDF pengguna. File ini dikecualikan dari Git. Jangan menerbitkan PDF tanpa izin. Setelah kloning, salin PDF yang identik ke data/pedoman.pdf. Aplikasi memeriksa SHA-256 agar sitasi tidak bergeser. Untuk demo lokal cukup gunakan ZIP. Hosting publik juga menyediakan tombol unduh PDF sehingga perlu izin distribusi terlebih dahulu. Jangan mengunggah seluruh ZIP ke repositori publik.

## Alur presentasi
1. Tunjukkan sumber data dan bedakan nomor halaman PDF dan cetak.
2. Tanyakan margin, buka sumber dan cocokkan dengan halaman cetak 34.
3. Coba panjang skripsi dan jelaskan perbedaan bahasa.
4. Uji pertanyaan jadwal. Bandingkan kasus Zotero pada kedua CSV.
5. Jelaskan bahwa pengujian lokal mengukur kecocokan halaman dan kata kunci pada set pengembangan, bukan validasi independen atau pengukuran Gemini.
