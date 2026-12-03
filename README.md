# Python OOP: Basic Classes and Methods

Repository pembelajaran **Python Object-Oriented Programming (OOP): Basic Classes and Methods**, disusun dari materi live session *RevoU SE Python Class 5*.

Fokus materi:
- Perbedaan dictionary dan class
- Konsep OOP: class, object/instance, attribute, method
- `__init__`, `self`, dan independensi antar instance
- Instance methods: membaca data, mengubah state, mengembalikan nilai
- Composition: `Cart` memiliki banyak objek `Product`
- Studi kasus toko sederhana: produk, keranjang, diskon, dan total belanja

## Struktur level

| Level | Target pembelajar | Fokus |
|---|---|---|
| `level-0-non-tech` | Non-tech background | Analogi, konsep, contoh sehari-hari, Python sangat dasar |
| `level-1-associate-junior` | Career switcher / associate junior | Menulis class pertama, `__init__`, `self`, method dasar |
| `level-2-junior` | Junior software engineer | Method yang mengubah state, composition, validasi, mini project |
| `level-3-mid-level` | Mid-level engineer | Desain class, immutability, dataclass, type hints, testing, refactor |

Setiap folder level memiliki `requirements.txt` dan `.gitignore` agar dapat menggunakan virtual environment sendiri.

## Menjalankan level tertentu

```bash
cd level-1-associate-junior
python -m venv .venv
source .venv/bin/activate  # macOS/Linux
# Windows PowerShell:
# .venv\Scripts\Activate.ps1

pip install -r requirements.txt
python main.py
```

## Peta materi PDF

Materi PDF terdiri dari 22 halaman dan 13 langkah pembelajaran:

1. Warm-up: Dictionary vs. Class
2. Apa itu Object-Oriented Programming?
3. Mendefinisikan class: `__init__` dan `self`
4. Membuat object: instance dan independensi
5. Hands-On 1: `Product`
6. Kuis tengah materi
7. Instance methods
8. Merancang tiga method `Product`
9. Multiple classes: composition
10. Hands-On 2: menambah method
11. Kuis akhir materi
12. Hands-On 3: sistem toko sederhana
13. Wrap-up

## Cara menggunakan repository

1. Baca `COURSE_OUTLINE.md` untuk rencana kelas 2 jam 30 menit.
2. Buka `SCRIPT_BAHASA_INDONESIA.md` untuk naskah instruktur.
3. Masuk ke level sesuai kemampuan pembelajar.
4. Kerjakan `exercises/` sebelum melihat `solutions/`.
5. Jalankan test dengan `pytest` pada level 2 dan 3.
