# python-intro-in-class-day5

Repository pembelajaran **Python Object-Oriented Programming (OOP): Basic Classes and Methods**

Fokus materi:

- Perbedaan dictionary dan class
- Konsep OOP: class, object/instance, attribute, method
- `__init__`, `self`, dan independensi antar instance
- Instance methods: membaca data, mengubah state, mengembalikan nilai
- Composition: `Cart` memiliki banyak objek `Product`
- Studi kasus toko sederhana: produk, keranjang, diskon, dan total belanja

## Struktur level

| Level                      | Target pembelajar                  | Fokus                                                                |
| -------------------------- | ---------------------------------- | -------------------------------------------------------------------- |
| `level-0-non-tech`         | Non-tech background                | Analogi, konsep, contoh sehari-hari, Python sangat dasar             |
| `level-1-associate-junior` | Career switcher / associate junior | Menulis class pertama, `__init__`, `self`, method dasar              |
| `level-2-junior`           | Junior software engineer           | Method yang mengubah state, composition, validasi, mini project      |
| `level-3-mid-level`        | Mid-level engineer                 | Desain class, immutability, dataclass, type hints, testing, refactor |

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

tambahan untuk Windows PowerShell

```
Set-ExecutionPolicy -Scope Process -ExecutionPolicy RemoteSigned
.\.venv\Scripts\Activate.ps1
```

jika pip install -r requirements.txt failed `.\.venv\Scripts\python.exe -m pip install -r .\requirements.txt`

gunakan `deactivate` untuk keluar dari venv

gunakan `python -m pip install --upgrade pip` untuk upgrade pip (hanya jika dibutuhkan)

## Cara menggunakan repository

1. Masuk ke level sesuai kemampuan pembelajar.
2. Kerjakan `exercises/` sebelum melihat `solutions/`.
3. Jalankan test dengan `pytest` pada level 2 dan 3.

## Struktur Project

```
python-oop-basic-classes-methods/
├── README.md
├── .gitignore
├── level-0/
│   ├── requirements.txt
│   ├── .gitignore
│   ├── case_1_kue.py
│   └── case_2_kartu_member.py
├── level-1/
│   ├── requirements.txt
│   ├── .gitignore
│   ├── case_1_product.py
│   └── case_2_student.py
├── level-2/
│   ├── requirements.txt
│   ├── .gitignore
│   ├── case_1_cart.py
│   ├── case_2_library.py
│   └── test_level2.py
└── level-3/
    ├── requirements.txt
    ├── .gitignore
    ├── case_1_order_snapshot.py
    ├── case_2_inventory_service.py
    └── test_level3.py
```
