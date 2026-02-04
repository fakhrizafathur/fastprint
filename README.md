# Dokumentasi Aplikasi Product Management System - FastPrint Tes Programmer

## 📋 Daftar Isi
1. [Pengenalan](#pengenalan)
2. [Fitur Utama](#fitur-utama)
3. [Instalasi & Setup](#instalasi--setup)
4. [Struktur Database](#struktur-database)
5. [API Endpoints](#api-endpoints)
6. [Cara Penggunaan](#cara-penggunaan)
7. [Testing](#testing)
8. [Troubleshooting](#troubleshooting)

## 🎯 Pengenalan

Aplikasi ini adalah sistem manajemen produk yang dibangun menggunakan **Django Framework**. Aplikasi dapat mengintegrasikan data dari API eksternal, menyimpannya ke database MySQL, dan menyediakan interface untuk CRUD (Create, Read, Update, Delete) operations.

### Tech Stack
- **Backend**: Django 4.2.27
- **Database**: MySQL (melalui PyMySQL)
- **API Framework**: Django REST Framework
- **Frontend**: Bootstrap 5
- **Python Version**: 3.14.2

## ✨ Fitur Utama

### 1. **Sinkronisasi dari API** 
   - Mengambil data produk dari API eksternal
   - Autentikasi dengan username dan password (MD5 hash)
   - Menyimpan kategori, status, dan produk secara otomatis

### 2. **Manajemen Produk Lengkap**
   - ✅ Tambah produk baru
   - ✅ Edit produk yang sudah ada
   - ✅ Hapus produk dengan konfirmasi
   - ✅ Filter dan pencarian produk

### 3. **Validasi Form**
   - Nama produk harus diisi (tidak boleh kosong)
   - Harga harus berupa angka positif
   - Validasi dilakukan di sisi server dan client

### 4. **Tampilan Filter**
   - Tampil semua produk
   - Tampil hanya produk "bisa dijual"
   - Filter berdasarkan kategori
   - Pencarian produk berdasarkan nama

### 5. **Admin Panel Django**
   - Management interface untuk data master

## 🔧 Instalasi & Setup

### Prasyarat
- Python 3.8+
- MySQL Server berjalan
- Git

### Langkah-langkah Instalasi

1. **Clone Repository**
   ```bash
   git clone <repository-url>
   cd fastprint
   ```

2. **Buat Virtual Environment**
   ```bash
   python -m venv venv
   .\venv\Scripts\activate  # Windows
   source venv/bin/activate  # Linux/Mac
   ```

3. **Install Dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Setup Database**
   ```bash
   # Edit fastprint_test/settings.py sesuaikan MySQL credentials
   python manage.py migrate
   ```

5. **Buat Admin User** (Opsional)
   ```bash
   python manage.py createsuperuser
   ```

6. **Jalankan Server**
   ```bash
   python manage.py runserver
   ```

7. **Akses Aplikasi**
   - Homepage: http://localhost:8000/products/
   - Admin Panel: http://localhost:8000/admin/

### File Konfigurasi Penting

**Database Configuration** (settings.py):
```python
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.mysql',
        'NAME': 'fastprint_db',
        'USER': 'root',
        'PASSWORD': '',
        'HOST': '127.0.0.1',
        'PORT': '3306',
    }
}
```

## 🗄️ Struktur Database

### Table: Kategori
```
| Field         | Type      | Constraint |
|---------------|-----------|-----------|
| id_kategori   | INT       | PRIMARY KEY, AUTO_INCREMENT |
| nama_kategori | VARCHAR   | UNIQUE, NOT NULL |
```

### Table: Status
```
| Field      | Type      | Constraint |
|------------|-----------|-----------|
| id_status  | INT       | PRIMARY KEY, AUTO_INCREMENT |
| nama_status| VARCHAR   | UNIQUE, NOT NULL |
```

### Table: Produk
```
| Field        | Type      | Constraint |
|--------------|-----------|-----------|
| id_produk    | INT       | PRIMARY KEY, AUTO_INCREMENT |
| nama_produk  | VARCHAR   | NOT NULL |
| harga        | DECIMAL   | NOT NULL |
| kategori_id  | INT       | FOREIGN KEY (Kategori) |
| status_id    | INT       | FOREIGN KEY (Status) |
| created_at   | DATETIME  | AUTO_TIMESTAMP |
| updated_at   | DATETIME  | AUTO_TIMESTAMP |
```

## 🔗 API Endpoints

### REST API (via Django REST Framework)

#### Kategori
- `GET /products/api/kategori/` - List semua kategori
- `POST /products/api/kategori/` - Buat kategori baru
- `GET /products/api/kategori/{id}/` - Detail kategori
- `PUT /products/api/kategori/{id}/` - Update kategori
- `DELETE /products/api/kategori/{id}/` - Hapus kategori

#### Status
- `GET /products/api/status/` - List semua status
- `POST /products/api/status/` - Buat status baru
- `GET /products/api/status/{id}/` - Detail status
- `PUT /products/api/status/{id}/` - Update status
- `DELETE /products/api/status/{id}/` - Hapus status

#### Produk
- `GET /products/api/produk/` - List semua produk
- `POST /products/api/produk/` - Buat produk baru
- `GET /products/api/produk/{id}/` - Detail produk
- `PUT /products/api/produk/{id}/` - Update produk
- `DELETE /products/api/produk/{id}/` - Hapus produk
- `GET /products/api/produk/sellable/` - Produk yang bisa dijual
- `POST /products/api/produk/sync_from_api/` - Sinkronisasi dari API

### Web Interface

#### Produk Web Pages
- `GET /products/` - Daftar semua produk
- `GET /products/sellable/` - Produk bisa dijual
- `GET /products/create/` - Form tambah produk
- `POST /products/create/` - Submit tambah produk
- `GET /products/<id>/edit/` - Form edit produk
- `POST /products/<id>/edit/` - Submit edit produk
- `POST /products/<id>/delete/` - Hapus produk
- `POST /products/sync/` - Sinkronisasi dari API

## 👨‍💻 Cara Penggunaan

### 1. Sinkronisasi Data dari API

**Via Web Interface:**
1. Buka http://localhost:8000/products/
2. Klik tombol "🔄 Sinkronisasi dari API"
3. Tunggu proses selesai

**Via API:**
```bash
curl -X POST http://localhost:8000/products/api/produk/sync_from_api/
```

### 2. Tampil Semua Produk
1. Buka http://localhost:8000/products/
2. Lihat daftar semua produk dalam tabel
3. Gunakan filter untuk mencari produk spesifik

### 3. Tampil Produk Bisa Dijual
1. Buka http://localhost:8000/products/sellable/
2. Hanya produk dengan status "bisa dijual" yang ditampilkan

### 4. Tambah Produk Baru
1. Klik tombol "➕ Tambah Produk"
2. Isi form:
   - **Nama Produk**: Wajib diisi (string)
   - **Harga**: Wajib diisi (angka positif)
   - **Kategori**: Opsional (pilih dari list)
   - **Status**: Opsional (pilih dari list)
3. Klik "➕ Tambah Produk"

### 5. Edit Produk
1. Di daftar produk, klik tombol "✏️ Edit"
2. Ubah data yang ingin diubah
3. Klik "💾 Simpan Perubahan"

### 6. Hapus Produk
1. Di daftar produk, klik tombol "🗑️ Hapus"
2. Konfirmasi penghapusan di modal
3. Produk akan dihapus dari database

### 7. Pencarian & Filter
- **Search**: Cari berdasarkan nama produk
- **Status Filter**: Filter produk berdasarkan status
- **Kategori Filter**: Filter produk berdasarkan kategori

## 🧪 Testing

### Test Manual

**Skenario 1: Tambah Produk**
```
1. Akses http://localhost:8000/products/create/
2. Isi form dengan:
   - Nama: "Laptop Dell XPS"
   - Harga: "15000000"
   - Kategori: "Elektronik"
   - Status: "bisa dijual"
3. Klik Tambah
✓ Produk berhasil ditambahkan
```

**Skenario 2: Validasi Form**
```
1. Akses http://localhost:8000/products/create/
2. Submit form tanpa mengisi nama
✓ Muncul pesan error: "Nama produk harus diisi"
```

**Skenario 3: Validasi Harga**
```
1. Akses http://localhost:8000/products/create/
2. Isi:
   - Nama: "Produk A"
   - Harga: "abc" (bukan angka)
3. Submit
✓ Muncul pesan error: "Harga harus berupa angka"
```

### API Testing dengan cURL

**Get Semua Produk:**
```bash
curl http://localhost:8000/products/api/produk/
```

**Tambah Produk:**
```bash
curl -X POST http://localhost:8000/products/api/produk/ \
  -H "Content-Type: application/json" \
  -d '{
    "nama_produk": "Produk Test",
    "harga": "50000",
    "kategori_id": 1,
    "status_id": 1
  }'
```

**Update Produk:**
```bash
curl -X PUT http://localhost:8000/products/api/produk/1/ \
  -H "Content-Type: application/json" \
  -d '{
    "nama_produk": "Produk Test Updated",
    "harga": "60000"
  }'
```

**Hapus Produk:**
```bash
curl -X DELETE http://localhost:8000/products/api/produk/1/
```

## 🐛 Troubleshooting

### Error: "mysqlclient 2.2.1 or newer is required"
**Solusi**: Sudah di-handle dalam `manage.py`. PyMySQL akan ter-install sebagai MySQLdb replacement.

### Error: "Can't connect to MySQL server"
**Solusi**: 
- Pastikan MySQL server berjalan
- Check credentials di settings.py
- Buat database: `CREATE DATABASE fastprint_db;`

### Template tidak ditemukan
**Solusi**:
- Pastikan `APP_DIRS = True` di TEMPLATES settings
- Templates sudah di-tempatkan di `products/templates/products/`

### Port 8000 sudah digunakan
**Solusi**:
```bash
python manage.py runserver 8001
```

## 📦 File Structure

```
fastprint/
├── manage.py
├── db.sqlite3
├── requirements.txt
├── fastprint_test/
│   ├── settings.py
│   ├── urls.py
│   ├── wsgi.py
│   └── asgi.py
├── products/
│   ├── models.py           # Database models
│   ├── views.py            # View functions & API viewsets
│   ├── serializers.py      # DRF serializers
│   ├── urls.py             # URL routing
│   ├── admin.py            # Admin panel config
│   ├── services.py         # Business logic
│   ├── management/
│   │   └── commands/
│   │       └── import_product.py
│   ├── migrations/
│   │   └── 0001_initial.py
│   └── templates/
│       └── products/
│           ├── base.html
│           ├── product_list.html
│           ├── product_sellable.html
│           └── product_form.html
└── venv/                   # Virtual environment
```

## 🔐 API Authentication (FastPrint External API)

### Credential Generation Pattern

Aplikasi menggunakan dynamic credential generation berdasarkan server time dari API:

**Username Format:**
```
tesprogrammer + DDMMYY + C + (day + month + 17)

Contoh untuk 2-Feb-2026:
tesprogrammer020226C21
(02 = day, 02 = month, 26 = year, 21 = 2+2+17)
```

**Password Format:**
```
MD5 hash dari: bisacoding-DD-MM-YY

Contoh untuk 2-Feb-2026:
MD5("bisacoding-02-02-26") = 47f13769e4e241b64c9804ac451870eb
```

### Implementasi di Code

Authentication dihandle di `products/services.py`:
- `generate_credentials()` - Generates username & password berdasarkan server time
- `get_server_time()` - Ekstrak server time dari HTTP Date header
- `fetch_products_from_api()` - POST request dengan credentials

### Testing

Test API integration dengan:
```bash
python test_api.py
```

Atau gunakan management command:
```bash
python manage.py sync_api
```

## 📝 Deployment

Untuk deploy ke production:

1. **Ubah DEBUG ke False**
   ```python
   DEBUG = False
   ALLOWED_HOSTS = ['your-domain.com']
   ```

2. **Gunakan Production Database** (PostgreSQL/MySQL yang lebih powerful)

3. **Konfigurasi Static Files & Media**

4. **Gunakan Production Server** (Gunicorn + Nginx)

5. **Setup SSL Certificate**

## 👤 Author
Tes Programmer - FastPrint
Tanggal: 02 Februari 2026

## 📞 Support
Untuk pertanyaan, hubungi:
- Email: prog3.fastprintsby@gmail.com
- Email: adm.hrdfastprint@gmail.com
