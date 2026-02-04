import requests
import hashlib
from datetime import datetime
from .models import Kategori, Status, Produk

BASE_URL = "https://recruitment.fastprint.co.id/tes/api_tes_programmer"


def get_server_time():
    """Get server time from API response headers"""
    try:
        response = requests.head(BASE_URL)
        # Try to get server time from Date header
        date_str = response.headers.get('Date')
        if date_str:
            # Parse HTTP date format
            from email.utils import parsedate_to_datetime
            server_datetime = parsedate_to_datetime(date_str)
            return server_datetime
    except:
        pass
    
    # Fallback to local time if can't get server time
    return datetime.now()


def generate_credentials():
    """Generate username and password based on server time
    Username format: tesprogrammer + DDMMYY + C + (day + month + 17)
    Password format: MD5(bisacoding-DD-MM-YY)
    
    Pattern discovered:
    - For 2-Feb-2026: tesprogrammer020226C21 where C = 21 = (2 + 2 + 17)
    """
    server_time = get_server_time()
    
    day = server_time.day
    month = server_time.month
    year = server_time.year % 100
    
    # Generate username: tesprogrammer + DDMMYY + C + (day + month + 17)
    c_value = day + month + 17
    username = f"tesprogrammer{day:02d}{month:02d}{year:02d}C{c_value:02d}"
    
    # Generate password: bisacoding-DD-MM-YY
    raw_password = f"bisacoding-{day:02d}-{month:02d}-{year:02d}"
    password = hashlib.md5(raw_password.encode()).hexdigest()
    
    return username, password


def generate_md5_password():
    """Generate MD5 password based on current date
    Format: bisacoding-DD-MM-YY (all 2 digits)
    Example: bisacoding-02-02-26
    """
    _, password = generate_credentials()
    return password


def get_session():
    """Create authenticated session with API"""
    session = requests.Session()
    username, password = generate_credentials()
    payload = {
        "username": username,
        "password": password
    }
    
    # Login first to get cookies
    response = session.post(BASE_URL, data=payload)
    print(f"DEBUG: Login response status: {response.status_code}")
    if response.status_code != 200:
        print(f"DEBUG: Login response: {response.text}")
    return session


def fetch_products_from_api():
    try:
        username, password = generate_credentials()

        # API expects POST method with credentials in body
        response = requests.post(
            BASE_URL,
            data={
                "username": username,
                "password": password
            },
            timeout=10
        )
        response.raise_for_status()

        return response.json()

    except Exception as e:
        print(f"Error fetching products: {str(e)}")
        return None


def save_products_from_api():
    """Fetch products from API and save to database"""
    data = fetch_products_from_api()
    
    if not data:
        return {"status": "error", "message": "Gagal mengambil data dari API"}
    
    # API uses "error" field, not "status". error=0 means success
    if data.get("error", 1) != 0:
        return {"status": "error", "message": data.get("message", "API returned error")}
    
    products = data.get("data", [])
    saved_count = 0
    error_count = 0
    
    for product_data in products:
        try:
            # Get or create kategori
            kategori = None
            if product_data.get("kategori"):
                kategori, _ = Kategori.objects.get_or_create(
                    nama_kategori=product_data["kategori"]
                )
            
            # Get or create status
            status = None
            if product_data.get("status"):
                status, _ = Status.objects.get_or_create(
                    nama_status=product_data["status"]
                )
            
            # Create or update product
            produk, created = Produk.objects.update_or_create(
                nama_produk=product_data.get("nama_produk"),
                defaults={
                    "harga": product_data.get("harga", 0),
                    "kategori": kategori,
                    "status": status,
                }
            )
            saved_count += 1
        except Exception as e:
            print(f"Error saving product {product_data}: {str(e)}")
            error_count += 1
    
    return {
        "status": "success",
        "saved": saved_count,
        "errors": error_count,
        "message": f"Berhasil menyimpan {saved_count} produk"
    }
