# FASTPRINT TES PROGRAMMER - COMPLETE GUIDE

## 📌 Ringkasan Solusi

Aplikasi Product Management System yang dibangun menggunakan **Django 4.2** dengan fitur lengkap:

### ✅ Semua Requirement Terpenuhi

1. ✅ **Ambil data dari API** - Menggunakan requests library dengan autentikasi MD5
2. ✅ **Database Design** - 3 table: Produk, Kategori, Status
3. ✅ **Simpan produk dari API** - Auto-sync dengan button dan command
4. ✅ **Tampilkan data** - Web interface dengan Bootstrap 5
5. ✅ **Filter "bisa dijual"** - Halaman khusus `/products/sellable/`
6. ✅ **CRUD Operations** - Create, Read, Update, Delete lengkap
7. ✅ **Form Validation** - Nama wajib diisi, Harga harus angka
8. ✅ **Delete Confirmation** - Modal confirmation sebelum hapus
9. ✅ **Framework Django** - Menggunakan DRF serializers
10. ✅ **Database MySQL** - Dengan PyMySQL adapter
11. ✅ **Dokumentasi Lengkap** - README.md, SETUP.md, API_DOCUMENTATION.md

---

## 🚀 Quick Start

### 1. Setup (5 menit)

```bash
# Clone repository
git clone <url>
cd fastprint

# Setup virtual environment
python -m venv venv
.\venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Create database
# MySQL: CREATE DATABASE fastprint_db;

# Run migrations
python manage.py migrate

# Start server
python manage.py runserver
```

### 2. Akses Aplikasi

- **Web**: http://localhost:8000/products/
- **Admin**: http://localhost:8000/admin/
- **API**: http://localhost:8000/products/api/

---

## 📁 Struktur Project

```
fastprint/
├── README.md                      # Dokumentasi lengkap
├── SETUP.md                       # Setup guide
├── API_DOCUMENTATION.md           # API docs
├── requirements.txt               # Dependencies
├── manage.py                      # Django CLI
├── test_api.py                    # Test script
├── .gitignore                     # Git ignore
│
├── fastprint_test/                # Project settings
│   ├── settings.py                # Database & apps config
│   ├── urls.py                    # Main URL routing
│   ├── wsgi.py                    # Production
│   └── asgi.py                    # Async
│
├── products/                      # Main application
│   ├── models.py                  # 3 Models: Kategori, Status, Produk
│   ├── views.py                   # 9 views + API viewsets
│   ├── serializers.py             # DRF serializers
│   ├── urls.py                    # App routing
│   ├── admin.py                   # Django admin config
│   ├── services.py                # API integration logic
│   │
│   ├── management/
│   │   └── commands/
│   │       └── sync_api.py        # Management command
│   │
│   ├── migrations/
│   │   ├── 0001_initial.py        # Initial migration
│   │   └── __init__.py
│   │
│   └── templates/products/
│       ├── base.html              # Base template
│       ├── product_list.html      # List all products
│       ├── product_sellable.html  # Sellable products
│       └── product_form.html      # Add/Edit form
│
└── venv/                          # Virtual environment
```

---

## 🔌 Database Schema

### Kategori Table
```sql
CREATE TABLE products_kategori (
  id_kategori INT PRIMARY KEY AUTO_INCREMENT,
  nama_kategori VARCHAR(100) UNIQUE NOT NULL
);
```

### Status Table
```sql
CREATE TABLE products_status (
  id_status INT PRIMARY KEY AUTO_INCREMENT,
  nama_status VARCHAR(100) UNIQUE NOT NULL
);
```

### Produk Table
```sql
CREATE TABLE products_produk (
  id_produk INT PRIMARY KEY AUTO_INCREMENT,
  nama_produk VARCHAR(255) NOT NULL,
  harga DECIMAL(10, 2) NOT NULL,
  kategori_id INT FOREIGN KEY REFERENCES products_kategori,
  status_id INT FOREIGN KEY REFERENCES products_status,
  created_at DATETIME AUTO_TIMESTAMP,
  updated_at DATETIME AUTO_UPDATE_TIMESTAMP
);
```

---

## 🌐 Web Interface Features

### 1. **Daftar Semua Produk** (`/products/`)
- ✅ Tabel lengkap dengan semua data
- ✅ Filter berdasarkan Status
- ✅ Filter berdasarkan Kategori
- ✅ Pencarian berdasarkan nama
- ✅ Button: Edit, Hapus, Sinkronisasi

### 2. **Produk Bisa Dijual** (`/products/sellable/`)
- ✅ Hanya tampil produk dengan status "bisa dijual"
- ✅ Filter kategori
- ✅ Pencarian produk

### 3. **Tambah Produk** (`/products/create/`)
- ✅ Form dengan validasi
- ✅ Error messages
- ✅ Dropdown kategori & status

### 4. **Edit Produk** (`/products/<id>/edit/`)
- ✅ Pre-filled data
- ✅ Validasi form
- ✅ Update kategori & status

### 5. **Hapus Produk** (Modal confirmation)
- ✅ Konfirmasi sebelum hapus
- ✅ Alert dengan nama produk
- ✅ Batal atau hapus

---

## 🔗 API Endpoints

### REST API (Django REST Framework)

```
# Kategori
GET    /products/api/kategori/
POST   /products/api/kategori/
GET    /products/api/kategori/{id}/
PUT    /products/api/kategori/{id}/
DELETE /products/api/kategori/{id}/

# Status
GET    /products/api/status/
POST   /products/api/status/
GET    /products/api/status/{id}/
PUT    /products/api/status/{id}/
DELETE /products/api/status/{id}/

# Produk
GET    /products/api/produk/                 # List semua
GET    /products/api/produk/?search=laptop   # Pencarian
GET    /products/api/produk/?status_id=1     # Filter status
GET    /products/api/produk/{id}/            # Detail
POST   /products/api/produk/                 # Tambah
PUT    /products/api/produk/{id}/            # Update
DELETE /products/api/produk/{id}/            # Hapus
GET    /products/api/produk/sellable/        # Produk bisa dijual
POST   /products/api/produk/sync_from_api/   # Sinkronisasi
```

---

## ✅ Validasi Form

### Nama Produk
```
- Wajib diisi (tidak boleh kosong/whitespace)
- Max 255 karakter
- Error: "Nama produk harus diisi"
```

### Harga
```
- Wajib diisi
- Harus berupa angka (integer atau decimal)
- Harus >= 0 (tidak boleh negatif)
- Errors:
  - "Harga harus berupa angka" (jika bukan angka)
  - "Harga harus berupa angka positif" (jika negatif)
```

### Kategori & Status
```
- Optional
- Pilih dari dropdown
```

---

## 🔐 API Authentication

### External API Integration
```python
# Username
tesprogrammer020226C20

# Password (MD5)
MD5("bisacoding-DD-MM-YY")
# Contoh: bisacoding-02-02-26

# Base URL
https://recruitment.fastprint.co.id/tes/api_tes_programmer
```

### Session-based
- Autentikasi dilakukan otomatis di `services.py`
- Cookies disimpan untuk subsequent requests
- Semua endpoint authenticated

---

## 📊 Data Sync dari API

### Method 1: Via Web Button
```
1. Buka http://localhost:8000/products/
2. Klik "🔄 Sinkronisasi dari API"
3. Tunggu selesai
```

### Method 2: Via Command Line
```bash
python manage.py sync_api
```

### Method 3: Via API Endpoint
```bash
curl -X POST http://localhost:8000/products/api/produk/sync_from_api/
```

### Process
1. Fetch data dari API eksternal
2. Parse JSON response
3. Create atau Get-Create Kategori
4. Create atau Get-Create Status
5. Create atau Update Produk
6. Return result (saved count, error count)

---

## 📝 Admin Panel

Akses: http://localhost:8000/admin/

**Features:**
- ✅ List view semua produk, kategori, status
- ✅ Search & filter
- ✅ Inline editing
- ✅ Custom readonly fields
- ✅ Fieldsets organization

---

## 🧪 Testing

### Test Script (`test_api.py`)
```bash
python test_api.py
```

Includes:
- API fetch test
- Database save test
- Stats & reporting
- Validation test

### Manual Testing
```bash
# Test tambah produk
curl -X POST http://localhost:8000/products/api/produk/ \
  -H "Content-Type: application/json" \
  -d '{"nama_produk":"Test","harga":"10000"}'

# Test filter
curl 'http://localhost:8000/products/api/produk/?search=laptop'

# Test update
curl -X PUT http://localhost:8000/products/api/produk/1/ \
  -H "Content-Type: application/json" \
  -d '{"nama_produk":"Updated"}'
```

---

## 🛠️ Development Commands

```bash
# Create superuser
python manage.py createsuperuser

# Run migrations
python manage.py migrate

# Make migrations
python manage.py makemigrations

# Run server
python manage.py runserver

# Run tests
python manage.py test products

# Shell Django
python manage.py shell

# Sync API
python manage.py sync_api

# Collect static
python manage.py collectstatic

# Dump data
python manage.py dumpdata products > products.json

# Load data
python manage.py loaddata products.json

# Clear cache
python manage.py clear_cache
```

---

## 🔧 Troubleshooting

### MySQL Connection Error
```
Error: Can't connect to MySQL server

Solution:
1. Pastikan MySQL running
2. Check credentials di settings.py
3. CREATE DATABASE fastprint_db;
```

### Port 8000 Sudah Digunakan
```
python manage.py runserver 8001
```

### Module Not Found
```
pip install -r requirements.txt
```

### Template Not Found
```
1. Pastikan templates di: products/templates/products/
2. Pastikan APP_DIRS = True di settings.py
```

### Static Files Not Loading
```
python manage.py collectstatic
```

---

## 📦 Dependencies

```
Django==4.2.27           # Web framework
djangorestframework==3.16.1  # REST API
PyMySQL==1.1.2           # MySQL driver
requests==2.32.5         # HTTP client
python-decouple==3.8     # Env management
```

---

## 🚀 Production Deployment

### Checklist

- [ ] Set `DEBUG = False`
- [ ] Configure `ALLOWED_HOSTS`
- [ ] Setup production database (PostgreSQL recommended)
- [ ] Collect static files
- [ ] Setup SSL certificates
- [ ] Use production server (Gunicorn + Nginx)
- [ ] Configure logging
- [ ] Setup monitoring
- [ ] Configure backups
- [ ] Setup CI/CD

### Deployment Commands

```bash
# Collect static files
python manage.py collectstatic --noinput

# Run migrations
python manage.py migrate

# Create cache table
python manage.py createcachetable

# Run with Gunicorn
gunicorn fastprint_test.wsgi:application --bind 0.0.0.0:8000
```

---

## 📚 Documentation Files

1. **README.md** - Dokumentasi lengkap, fitur, setup, deployment
2. **SETUP.md** - Setup guide, troubleshooting, API endpoints summary
3. **API_DOCUMENTATION.md** - Lengkap REST API reference
4. **This File** - Complete guide overview

---

## 💡 Tips & Best Practices

### Security
- ✅ Use environment variables untuk credentials
- ✅ Enable HTTPS di production
- ✅ Validate all inputs
- ✅ Use CSRF tokens (sudah included)

### Performance
- ✅ Use pagination untuk large datasets
- ✅ Add database indexes
- ✅ Cache frequently accessed data
- ✅ Optimize database queries

### Code Quality
- ✅ Follow PEP 8
- ✅ Use type hints
- ✅ Write tests
- ✅ Document code

### Maintenance
- ✅ Regular backups
- ✅ Monitor logs
- ✅ Update dependencies
- ✅ Version control everything

---

## 📞 Support

Untuk pertanyaan atau masalah, hubungi:

**Email:**
- prog3.fastprintsby@gmail.com
- adm.hrdfastprint@gmail.com

**Subject Format:**
```
Test Programmer - [Nama Pelamar]
```

---

## 📅 Project Info

- **Created**: 02 February 2026
- **Django Version**: 4.2.27
- **Python Version**: 3.8+
- **Database**: MySQL
- **Framework**: Django REST Framework

---

## ✨ Next Steps

Setelah setup aplikasi, lakukan:

1. ✅ Test semua CRUD operations
2. ✅ Sinkronisasi data dari API
3. ✅ Verify semua validasi bekerja
4. ✅ Test di berbagai browser
5. ✅ Setup production deployment
6. ✅ Create GitHub repository
7. ✅ Send repository link to email

---

**Happy Coding! 🚀**
