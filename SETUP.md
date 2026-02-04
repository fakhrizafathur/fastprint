# SETUP GUIDE - FastPrint Tes Programmer

## Quick Start (Windows)

### 1. Clone Repository
```bash
git clone <your-repo-url>
cd fastprint
```

### 2. Create Virtual Environment
```bash
python -m venv venv
.\venv\Scripts\activate
```

### 3. Install Dependencies
```bash
pip install -r requirements.txt
```

### 4. Setup Database
Buat database di MySQL:
```sql
CREATE DATABASE fastprint_db;
```

Edit `fastprint_test/settings.py` jika MySQL credentials berbeda:
```python
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.mysql',
        'NAME': 'fastprint_db',
        'USER': 'root',
        'PASSWORD': 'your_password',  # Edit sesuai password MySQL Anda
        'HOST': '127.0.0.1',
        'PORT': '3306',
    }
}
```

### 5. Run Migrations
```bash
python manage.py migrate
```

### 6. Jalankan Server
```bash
python manage.py runserver
```

### 7. Akses Aplikasi
- **Homepage**: http://localhost:8000/products/
- **Admin Panel**: http://localhost:8000/admin/

### 8. (Optional) Buat Admin User
```bash
python manage.py createsuperuser
```

## Fitur Utama - Cara Menggunakan

### Sinkronisasi dari API
1. Buka http://localhost:8000/products/
2. Klik tombol "🔄 Sinkronisasi dari API"
3. Data akan otomatis tersimpan ke database

### Lihat Semua Produk
- URL: http://localhost:8000/products/
- Tampilkan semua produk dengan filter dan pencarian

### Lihat Produk Bisa Dijual
- URL: http://localhost:8000/products/sellable/
- Hanya tampilkan produk dengan status "bisa dijual"

### Tambah Produk
1. Klik tombol "➕ Tambah Produk"
2. Isi form (Nama & Harga wajib)
3. Klik "➕ Tambah Produk"

### Edit Produk
1. Di list produk, klik "✏️ Edit"
2. Ubah data
3. Klik "💾 Simpan Perubahan"

### Hapus Produk
1. Di list produk, klik "🗑️ Hapus"
2. Konfirmasi penghapusan
3. Produk terhapus

## Perintah Berguna

```bash
# Sinkronisasi via command line
python manage.py sync_api

# Buat admin user
python manage.py createsuperuser

# Lihat URL routes
python manage.py show_urls

# Run tests
python manage.py test

# Cleanup database
python manage.py flush
```

## Troubleshooting

### MySQL tidak berjalan
```bash
# Windows (jika pakai XAMPP/WAMP)
# Pastikan MySQL service berjalan di Services (services.msc)
```

### Port 8000 sudah digunakan
```bash
python manage.py runserver 8001
```

### Module tidak ditemukan
```bash
pip install -r requirements.txt
```

### Template/Static files tidak muncul
```bash
python manage.py collectstatic
```

## API Documentation

### REST API Endpoints

**List Produk:**
```
GET /products/api/produk/
```

**Detail Produk:**
```
GET /products/api/produk/{id}/
```

**Tambah Produk:**
```
POST /products/api/produk/
Content-Type: application/json

{
  "nama_produk": "Laptop",
  "harga": "15000000",
  "kategori_id": 1,
  "status_id": 1
}
```

**Update Produk:**
```
PUT /products/api/produk/{id}/
Content-Type: application/json

{
  "nama_produk": "Laptop Updated",
  "harga": "16000000"
}
```

**Hapus Produk:**
```
DELETE /products/api/produk/{id}/
```

**Produk Bisa Dijual:**
```
GET /products/api/produk/sellable/
```

**Sinkronisasi API:**
```
POST /products/api/produk/sync_from_api/
```

## Validasi Form

### Nama Produk
- ✅ Harus diisi (tidak boleh kosong)
- ✅ String apa saja diterima
- ❌ Error jika kosong

### Harga
- ✅ Harus berupa angka
- ✅ Harus positif (tidak boleh negatif)
- ✅ Bisa punya desimal (contoh: 50000.50)
- ❌ Error jika kosong
- ❌ Error jika bukan angka
- ❌ Error jika negatif

## Struktur File

```
fastprint/
├── README.md                 # Dokumentasi lengkap
├── SETUP.md                  # File ini
├── requirements.txt          # Dependencies
├── manage.py                 # Django management
├── test_api.py               # Test script
├── db.sqlite3                # Database (SQLite untuk dev)
│
├── fastprint_test/           # Project settings
│   ├── settings.py           # Database & app config
│   ├── urls.py               # Main URL routing
│   ├── wsgi.py
│   └── asgi.py
│
├── products/                 # Main app
│   ├── models.py             # Database models
│   ├── views.py              # Views & API endpoints
│   ├── serializers.py        # DRF serializers
│   ├── urls.py               # App URL routing
│   ├── admin.py              # Admin config
│   ├── services.py           # API integration
│   │
│   ├── management/
│   │   └── commands/
│   │       └── sync_api.py   # Management command
│   │
│   ├── migrations/           # Database migrations
│   │
│   └── templates/            # HTML templates
│       └── products/
│           ├── base.html
│           ├── product_list.html
│           ├── product_sellable.html
│           └── product_form.html
│
└── venv/                     # Virtual environment
```

## Next Steps

1. ✅ Setup aplikasi sesuai guide
2. ✅ Sinkronisasi data dari API
3. ✅ Test semua fitur CRUD
4. ✅ Customize design (CSS/Bootstrap)
5. ✅ Deploy ke server production
6. ✅ Setup monitoring & logging

## Contact
- Email: prog3.fastprintsby@gmail.com
- Email: adm.hrdfastprint@gmail.com
