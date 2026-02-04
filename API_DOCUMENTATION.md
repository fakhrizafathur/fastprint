# API DOCUMENTATION - FastPrint Product Management

## 🔐 Autentikasi API (FastPrint External API)

### ✅ Status: FULLY IMPLEMENTED & TESTED

API eksternal (recruitment.fastprint.co.id) menggunakan dynamic credential generation berdasarkan server time.

### Credential Generation

**Username Format:**
```
tesprogrammer + DDMMYY + C + (day + month + 17)

Contoh untuk 2-Feb-2026:
- Tanggal/Bulan/Tahun: 02/02/26
- C value: 2 + 2 + 17 = 21
- Username: tesprogrammer020226C21
```

**Password Format:**
```
MD5 hash dari: bisacoding-DD-MM-YY

Contoh:
- Raw: bisacoding-02-02-26
- MD5: 47f13769e4e241b64c9804ac451870eb
```

### Implementation Details

- Server time diambil dari HTTP Date header (bukan client time)
- Credentials dibuat dinamis di `products/services.py`
- API requires POST method
- Response format: `{"error": 0, "data": [...]}`

### Testing

```bash
# Via management command
python manage.py sync_api

# Via test script
python test_api.py
```

---

## Base URL

```
http://localhost:8000/products/
http://localhost:8000/api/
```

## REST API Endpoints

### 1. KATEGORI (Categories)

#### List Semua Kategori
```
GET /api/kategori/
```

**Response:**
```json
[
  {
    "id_kategori": 1,
    "nama_kategori": "Elektronik"
  },
  {
    "id_kategori": 2,
    "nama_kategori": "Furniture"
  }
]
```

#### Detail Kategori
```
GET /api/kategori/{id}/
```

**Response:**
```json
{
  "id_kategori": 1,
  "nama_kategori": "Elektronik"
}
```

#### Tambah Kategori
```
POST /api/kategori/
Content-Type: application/json

{
  "nama_kategori": "Perlengkapan Kantor"
}
```

**Response (201 Created):**
```json
{
  "id_kategori": 3,
  "nama_kategori": "Perlengkapan Kantor"
}
```

#### Update Kategori
```
PUT /api/kategori/{id}/
PATCH /api/kategori/{id}/
Content-Type: application/json

{
  "nama_kategori": "Perlengkapan Kantor Updated"
}
```

#### Hapus Kategori
```
DELETE /api/kategori/{id}/
```

**Response (204 No Content)**

---

### 2. STATUS

#### List Semua Status
```
GET /api/status/
```

**Response:**
```json
[
  {
    "id_status": 1,
    "nama_status": "bisa dijual"
  },
  {
    "id_status": 2,
    "nama_status": "tidak bisa dijual"
  }
]
```

#### Detail Status
```
GET /api/status/{id}/
```

#### Tambah Status
```
POST /api/status/
Content-Type: application/json

{
  "nama_status": "limited edition"
}
```

#### Update Status
```
PUT /api/status/{id}/
PATCH /api/status/{id}/
Content-Type: application/json

{
  "nama_status": "limited edition updated"
}
```

#### Hapus Status
```
DELETE /api/status/{id}/
```

---

### 3. PRODUK (Products)

#### List Semua Produk
```
GET /api/produk/
```

**Query Parameters:**
- `search`: Cari berdasarkan nama produk
- `status_id`: Filter berdasarkan status ID
- `kategori_id`: Filter berdasarkan kategori ID

**Example:**
```
GET /api/produk/?search=laptop&status_id=1&kategori_id=1
```

**Response:**
```json
{
  "count": 10,
  "next": null,
  "previous": null,
  "results": [
    {
      "id_produk": 1,
      "nama_produk": "Laptop Dell XPS",
      "harga": "15000000.00",
      "kategori": {
        "id_kategori": 1,
        "nama_kategori": "Elektronik"
      },
      "status": {
        "id_status": 1,
        "nama_status": "bisa dijual"
      },
      "created_at": "2026-02-02T10:30:00Z",
      "updated_at": "2026-02-02T10:30:00Z"
    }
  ]
}
```

#### Detail Produk
```
GET /api/produk/{id}/
```

#### Tambah Produk
```
POST /api/produk/
Content-Type: application/json

{
  "nama_produk": "Monitor LG 27 Inch",
  "harga": "3500000.00",
  "kategori_id": 1,
  "status_id": 1
}
```

**Response (201 Created):**
```json
{
  "id_produk": 101,
  "nama_produk": "Monitor LG 27 Inch",
  "harga": "3500000.00",
  "kategori": {
    "id_kategori": 1,
    "nama_kategori": "Elektronik"
  },
  "status": {
    "id_status": 1,
    "nama_status": "bisa dijual"
  },
  "created_at": "2026-02-02T15:45:00Z",
  "updated_at": "2026-02-02T15:45:00Z"
}
```

#### Update Produk
```
PUT /api/produk/{id}/
PATCH /api/produk/{id}/
Content-Type: application/json

{
  "nama_produk": "Monitor LG 27 Inch 144Hz",
  "harga": "4000000.00",
  "status_id": 1
}
```

#### Hapus Produk
```
DELETE /api/produk/{id}/
```

**Response (204 No Content)**

#### Produk Bisa Dijual
```
GET /api/produk/sellable/
```

**Response:**
```json
[
  {
    "id_produk": 1,
    "nama_produk": "Laptop Dell XPS",
    "harga": "15000000.00",
    "kategori": { ... },
    "status": {
      "id_status": 1,
      "nama_status": "bisa dijual"
    },
    ...
  }
]
```

#### Sinkronisasi dari API
```
POST /api/produk/sync_from_api/
```

**Response:**
```json
{
  "status": "success",
  "saved": 50,
  "errors": 0,
  "message": "Berhasil menyimpan 50 produk"
}
```

---

## WEB INTERFACE ENDPOINTS

### Pages

#### Daftar Semua Produk
```
GET /products/
```
- Tampilkan semua produk dalam tabel
- Dengan filter status, kategori, dan pencarian
- Tombol edit, hapus, dan sinkronisasi

#### Produk Bisa Dijual
```
GET /products/sellable/
```
- Tampilkan hanya produk dengan status "bisa dijual"
- Dengan filter kategori dan pencarian

#### Form Tambah Produk
```
GET /products/create/
```
- Form untuk menambah produk baru

#### Submit Tambah Produk
```
POST /products/create/
```
- Submit form tambah produk
- Field: `nama_produk`, `harga`, `kategori`, `status`

#### Form Edit Produk
```
GET /products/<id>/edit/
```
- Form untuk edit produk
- Pre-filled dengan data produk

#### Submit Edit Produk
```
POST /products/<id>/edit/
```
- Submit form edit produk

#### Hapus Produk
```
POST /products/<id>/delete/
```
- Hapus produk dengan ID tertentu
- Redirect ke daftar produk

#### Sinkronisasi
```
POST /products/sync/
```
- Sinkronisasi produk dari API eksternal

---

## Error Responses

### 400 Bad Request
```json
{
  "nama_produk": ["Nama produk harus diisi"],
  "harga": ["Harga harus berupa angka"]
}
```

### 404 Not Found
```json
{
  "detail": "Not found."
}
```

### 500 Internal Server Error
```json
{
  "detail": "Internal server error"
}
```

---

## Validasi Form

### Nama Produk
- ✅ Required (wajib diisi)
- ✅ Max 255 karakter
- ✅ String apa saja

**Error Messages:**
- "Nama produk harus diisi" - jika kosong

### Harga
- ✅ Required (wajib diisi)
- ✅ Tipe: Decimal (10 digit, 2 desimal)
- ✅ Harus >= 0

**Error Messages:**
- "Harga harus berupa angka" - jika bukan angka
- "Harga harus berupa angka positif" - jika negatif

### Kategori
- ❌ Optional
- ✅ Foreign Key ke Kategori table

### Status
- ❌ Optional
- ✅ Foreign Key ke Status table

---

## Contoh Request dengan cURL

### Fetch Produk
```bash
curl http://localhost:8000/products/api/produk/
```

### Tambah Produk
```bash
curl -X POST http://localhost:8000/products/api/produk/ \
  -H "Content-Type: application/json" \
  -d '{
    "nama_produk": "Keyboard Mechanical",
    "harga": "1500000",
    "kategori_id": 1,
    "status_id": 1
  }'
```

### Update Produk
```bash
curl -X PUT http://localhost:8000/products/api/produk/1/ \
  -H "Content-Type: application/json" \
  -d '{
    "nama_produk": "Keyboard Mechanical Updated",
    "harga": "1700000"
  }'
```

### Hapus Produk
```bash
curl -X DELETE http://localhost:8000/products/api/produk/1/
```

### Filter Produk
```bash
# Cari laptop
curl 'http://localhost:8000/products/api/produk/?search=laptop'

# Filter by status
curl 'http://localhost:8000/products/api/produk/?status_id=1'

# Filter by kategori
curl 'http://localhost:8000/products/api/produk/?kategori_id=1'
```

---

## Contoh Request dengan Python

```python
import requests
import json

BASE_URL = "http://localhost:8000/products/api"

# List produk
response = requests.get(f"{BASE_URL}/produk/")
products = response.json()

# Tambah produk
new_product = {
    "nama_produk": "Mouse Wireless",
    "harga": "250000",
    "kategori_id": 1,
    "status_id": 1
}
response = requests.post(
    f"{BASE_URL}/produk/",
    json=new_product
)
print(response.json())

# Update produk
update_data = {
    "nama_produk": "Mouse Wireless Pro",
    "harga": "350000"
}
response = requests.put(
    f"{BASE_URL}/produk/1/",
    json=update_data
)

# Hapus produk
response = requests.delete(f"{BASE_URL}/produk/1/")

# Sinkronisasi dari API
response = requests.post(f"{BASE_URL}/produk/sync_from_api/")
result = response.json()
print(f"Saved: {result['saved']} products")
```

---

## Pagination

API menggunakan pagination dengan default 20 items per page.

```
GET /api/produk/?page=1&page_size=10
```

**Response:**
```json
{
  "count": 150,
  "next": "http://localhost:8000/products/api/produk/?page=2",
  "previous": null,
  "results": [ ... ]
}
```

---

## Rate Limiting

Tidak ada rate limiting untuk development. Untuk production, rekomendasikan menggunakan Django Throttle.

---

## CORS Headers

API belum dikonfigurasi untuk CORS. Untuk production, install `django-cors-headers`:

```bash
pip install django-cors-headers
```

Tambah ke INSTALLED_APPS:
```python
INSTALLED_APPS = [
    # ...
    'corsheaders',
]

MIDDLEWARE = [
    'corsheaders.middleware.CorsMiddleware',
    # ...
]

CORS_ALLOWED_ORIGINS = [
    "http://localhost:3000",
    "http://localhost:8000",
]
```

---

## Status Code Reference

| Code | Meaning |
|------|---------|
| 200 | OK - Request berhasil |
| 201 | Created - Resource berhasil dibuat |
| 204 | No Content - Request berhasil, tidak ada response body |
| 400 | Bad Request - Validasi gagal |
| 404 | Not Found - Resource tidak ditemukan |
| 500 | Internal Server Error - Server error |

---

## Version
**API Version**: 1.0  
**Last Updated**: 02 February 2026  
**Django Version**: 4.2.27  
**DRF Version**: 3.16.1
