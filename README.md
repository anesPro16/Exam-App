# Aplikasi Ujian/Kuis CLI Berbasis Python

Aplikasi Ujian/Kuis interaktif berbasis *Command Line Interface* (CLI) yang dibangun menggunakan bahasa pemrograman Python. Project ini mengimplementasikan konsep *Object-Oriented Programming* (OOP) untuk menciptakan arsitektur kode yang modular, terstruktur, dan mudah dikembangkan.

Aplikasi ini sangat cocok digunakan untuk simulasi ujian pilihan ganda dengan fitur pengacakan yang dinamis.

---

## Fitur Utama

* **Penyimpanan Eksternal:** Membaca bank soal langsung dari file teks (`.txt`), sehingga penambahan soal tidak perlu mengubah *source code*.
* **Pengacakan Dinamis:** * Soal ujian selalu diacak urutannya setiap kali program dijalankan.
* Pilihan jawaban (A, B, C, D) diacak secara otomatis untuk setiap soal, mencegah pengguna menghafal posisi jawaban.


* **Validasi Input:** Menggunakan sistem validasi iteratif untuk memastikan pengguna hanya memasukkan opsi yang tersedia (A, B, C, atau D).
* **Kalkulasi Nilai Otomatis:** Menghitung jumlah jawaban benar, jawaban salah, dan memberikan persentase skor akhir di penghujung ujian.

---

## Struktur File dan Direktori

Project ini dibagi menjadi beberapa *module* (file) untuk menjaga kebersihan dan modularitas kode:

* **`main.py`**
Merupakan *entry point* (titik awal) aplikasi dijalankan. File ini berisi *class* `Exam` yang mengatur alur berjalannya ujian, mulai dari menerima tumpukan kartu soal, menampilkan soal ke layar, menerima input jawaban, hingga menampilkan hasil akhir (*score*).
* **`models.py`**
Berisi *class* `Question` yang mempresentasikan setiap individu soal. Di sinilah logika dasar setiap kartu soal berada, termasuk inisialisasi teks soal, pengacakan opsi jawaban secara mandiri saat soal dibuat, serta pengecekan untuk mencocokkan jawaban *user* dengan kunci jawaban.
* **`question_manager.py`**
Berisi *class* `QuestionBank` yang bertugas sebagai pengelola *database*. File ini membaca bank soal dari file teks, memisahkan format *string* menjadi *list*, mengubahnya menjadi sekumpulan *object* soal (`Question`), lalu mengacak tumpukan soal tersebut sebelum diserahkan ke sistem ujian.
* **`utils.py`**
Berisi fungsi utilitas tambahan, khususnya `get_valid_option()`, yang melakukan *looping* validasi untuk memastikan pengguna hanya menginputkan karakter `A`, `B`, `C`, atau `D` tanpa *case-sensitive* (huruf kecil/besar otomatis disesuaikan).
* **`question_data.txt`**
Merupakan database mentah penyimpan soal-soal ujian dalam format *string* spesifik.

---

## Cara Menjalankan Program

Untuk menjalankan aplikasi ini, pastikan Anda telah menginstal Python (minimal Python 3.12.0) di perangkat Anda.

1. Buka terminal atau *Command Prompt* (CMD).
2. Arahkan direktori terminal ke dalam folder project Anda menggunakan perintah `cd`:
```bash
cd path/to/folder/project

```


3. Eksekusi file `main.py` dengan perintah berikut:
```bash
python main.py

```


*(Gunakan `python3 main.py` pada Linux/macOS jika diperlukan).*

4. Aplikasi akan langsung berjalan, menampilkan tampilan **"Ujian Akhir Semester"**, dan mulai mengeluarkan soal pertama untuk Anda jawab.

---

## Cara Menambahkan Soal Baru

Anda bisa menambahkan soal baru dengan jumlah tidak terbatas secara langsung dari dalam file teks database, tanpa perlu menyentuh kode Python sama sekali.

1. Buka file **`question_data.txt`**.
2. Tambahkan soal baru di baris paling bawah.
3. **PENTING:** Anda harus mematuhi format penulisan berikut:
```text
Teks Pertanyaan Disini?|Jawaban_Benar,Opsi_Salah_1,Opsi_Salah_2,Opsi_Salah_3

```



### Aturan Format:

* Gunakan karakter **`|`** (*pipe*) untuk memisahkan **Teks Pertanyaan** dengan **Kumpulan Pilihan Jawaban**.
* Gunakan karakter **`,`** (*koma*) untuk memisahkan setiap **Pilihan Jawaban**.
* **Kunci Jawaban HARUS selalu diletakkan di urutan pertama** tepat setelah karakter `|`. Anda tidak perlu khawatir posisinya akan selalu berada di 'A', karena program (*class* `Question`) akan mengacak urutan jawaban ini secara internal sebelum ditampilkan ke layar.

### Contoh Penulisan:

```text
Siapakah penemu bahasa pemrograman Python?|Guido van Rossum,Elon Musk,Bill Gates,Mark Zuckerberg
Berapa hasil dari 10 + 15?|25,20,30,35
Apa ibukota Provinsi Jawa Barat?|Bandung,Jakarta,Surabaya,Semarang

```