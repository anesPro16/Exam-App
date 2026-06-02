# Interactive CLI Exam Application (Modular OOP)

Aplikasi Ujian Interaktif berbasis *Command Line Interface* (CLI) yang dibangun menggunakan bahasa Python dengan menerapkan arsitektur *Object-Oriented Programming* (OOP) secara modular. Proyek ini memisahkan setiap komponen kode berdasarkan tanggung jawabnya (*Separation of Concerns*) untuk menghasilkan sistem yang bersih, mudah dipelihara, dan dapat dikembangkan lebih lanjut.

## Fitur Utama

* **Implementasi OOP yang Solid:** Pembagian tanggung jawab yang jelas pada setiap kelas, menjaga enkapsulasi data dan fungsionalitas objek.
* **Sistem Pengacakan Ganda (Double Shuffle):** * Urutan tumpukan soal diacak secara global oleh kelas pengelola sebelum ujian dimulai.
    * Opsi pilihan jawaban (A, B, C, D) diacak secara mandiri di dalam setiap objek soal saat objek tersebut dibuat.
* **Penanganan Input Kebal Error (*Foolproof*):** Sistem divalidasi dengan perulangan tak terbatas hingga pengguna memasukkan pilihan opsi yang sah, mencegah aplikasi berhenti mendadak akibat salah ketik.

## Struktur Modul & Pemisahan Tugas

Proyek ini terbagi menjadi beberapa berkas modular dengan peran spesifik sebagai berikut:

* **`models.py` (Entitas Data)**
    * Memuat kelas `Question` yang merepresentasikan satu butir soal.
    * Bertanggung jawab mengacak opsi jawabannya sendiri menggunakan `random.shuffle()` ketika objek diinisialisasi.
    * Menampilkan teks pertanyaan beserta pilihan abjad (A, B, C, D) ke layar terminal.
    * Mencocokkan pilihan huruf dari pengguna dengan kunci jawaban yang benar secara akurat.

* **`question_manager.py` (Pengelola Bank Soal)**
    * Memuat kelas `QuestionBank` yang bertugas berinteraksi dengan penyimpanan eksternal.
    * Membaca baris demi baris teks dari file data kuis dengan penanganan *error* jika berkas tidak ditemukan.
    * Melakukan parsing teks, memisahkan komponen soal, pilihan, dan kunci jawaban, lalu membungkusnya menjadi kumpulan objek `Question`.
    * Menyediakan fungsi untuk mengacak urutan seluruh soal sebelum diserahkan ke sistem ujian.

* **`main.py` (Controller Utama Program)**
    * Memuat kelas `Exam` yang bertindak sebagai pengontrol jalannya alur ujian dari awal hingga selesai.
    * Mengelola jalannya sesi ujian (iterasi penampilan soal dan penangkapan input jawaban pengguna secara berurutan).
    * Menghitung akumulasi skor jawaban benar dan salah selama sesi berlangsung.
    * Melakukan kalkulasi nilai akhir dan mencetak persentase hasil ujian ke layar terminal.
    * Menjadi titik entri (*entry point*) utama untuk menjalankan aplikasi.

* **`utils.py` (Modul Utilitas)**
    * Menyediakan fungsi pembantu `get_valid_option`.
    * Memastikan dan memvalidasi bahwa input yang dimasukkan oleh pengguna mutlak berupa huruf pilihan yang sah (A, B, C, atau D).

* **`question_data.txt` (Penyimpanan Data Statis)**
    * Berfungsi sebagai database teks sederhana untuk menyimpan daftar pertanyaan, kunci jawaban, dan opsi pengecoh.
    * Menggunakan pemisah khusus: karakter pipa (`|`) untuk memisahkan pertanyaan dengan opsi jawaban, serta karakter koma (`,`) untuk memisahkan antar-pilihan jawaban.

## Format Bank Soal (`question_data.txt`)

Data soal di dalam berkas teks disimpan dengan format standar berikut:
```text
Teks Pertanyaan?|KunciJawabanBenar,PilihanDua,PilihanTiga,PilihanEmpat


## Cara Menjalankan

Semua file pemrograman di repositori ini didesain sebagai skrip mandiri yang dapat langsung kamu coba jalankan melalui terminal atau *command prompt*.

1. Buka terminal di perangkat komputer kamu.
2. Navigasikan *path* terminal masuk ke dalam folder tempat repositori ini disimpan.
3. Jalankan perintah eksekusi `python` diikuti dengan nama file skrip yang ingin dijalankan.

**Contoh mengeksekusi skrip utama (Main):**
```bash
python main.py