"""
Test script untuk testing API dan aplikasi
Run: python test_api.py
"""

import os

# Must be done before any Django imports
import pymysql
pymysql.install_as_MySQLdb()

# Override MySQLdb version checks if using PyMySQL
try:
    import MySQLdb
    if not hasattr(MySQLdb, '_original_version'):
        MySQLdb._original_version = MySQLdb.__version__
        MySQLdb.__version__ = '2.2.1'
        MySQLdb.version_info = (2, 2, 1, 'final', 0)
except:
    pass

import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'fastprint_test.settings')
django.setup()

from products.services import fetch_products_from_api, save_products_from_api
from products.models import Produk, Kategori, Status

def test_fetch_api():
    """Test fetching dari API"""
    print("=" * 60)
    print("TEST 1: Fetch Products from API")
    print("=" * 60)
    
    try:
        data = fetch_products_from_api()
        if data:
            print(f"✅ Successfully fetched data from API")
            print(f"   Status: {data.get('status')}")
            print(f"   Products count: {len(data.get('data', []))}")
            if data.get('data'):
                first_product = data['data'][0]
                print(f"\n   Sample Product:")
                for key, value in first_product.items():
                    print(f"     - {key}: {value}")
        else:
            print("❌ Failed to fetch data")
    except Exception as e:
        print(f"❌ Error: {str(e)}")

def test_save_products():
    """Test saving products to database"""
    print("\n" + "=" * 60)
    print("TEST 2: Save Products to Database")
    print("=" * 60)
    
    try:
        result = save_products_from_api()
        print(f"✅ {result['message']}")
        print(f"   Saved: {result['saved']} products")
        print(f"   Errors: {result['errors']} products")
    except Exception as e:
        print(f"❌ Error: {str(e)}")

def test_database_stats():
    """Test database statistics"""
    print("\n" + "=" * 60)
    print("TEST 3: Database Statistics")
    print("=" * 60)
    
    try:
        produk_count = Produk.objects.count()
        kategori_count = Kategori.objects.count()
        status_count = Status.objects.count()
        
        print(f"📦 Total Produk: {produk_count}")
        print(f"📂 Total Kategori: {kategori_count}")
        print(f"🏷️  Total Status: {status_count}")
        
        # Show some products
        if produk_count > 0:
            print(f"\n   5 Produk Terakhir:")
            for i, produk in enumerate(Produk.objects.all().order_by('-created_at')[:5], 1):
                print(f"   {i}. {produk.nama_produk} - Rp {produk.harga}")
        
        # Show sellable products
        try:
            sellable = Status.objects.get(nama_status__iexact='bisa dijual')
            sellable_count = Produk.objects.filter(status=sellable).count()
            print(f"\n✅ Produk Bisa Dijual: {sellable_count}")
        except:
            print(f"\n⚠️  Status 'bisa dijual' tidak ditemukan")
            
    except Exception as e:
        print(f"❌ Error: {str(e)}")

def test_validation():
    """Test form validation"""
    print("\n" + "=" * 60)
    print("TEST 4: Form Validation")
    print("=" * 60)
    
    try:
        from products.serializers import ProdukSerializer
        
        # Test 1: Missing nama_produk
        print("\n✓ Test 1: Missing nama_produk")
        serializer = ProdukSerializer(data={
            'harga': 100000,
        })
        if not serializer.is_valid():
            print(f"  ✅ Validation error caught: {serializer.errors}")
        
        # Test 2: Invalid harga (negative)
        print("\n✓ Test 2: Invalid harga (negative)")
        serializer = ProdukSerializer(data={
            'nama_produk': 'Test Produk',
            'harga': -5000,
        })
        if not serializer.is_valid():
            print(f"  ✅ Validation error caught: {serializer.errors}")
        
        # Test 3: Valid data
        print("\n✓ Test 3: Valid data")
        serializer = ProdukSerializer(data={
            'nama_produk': 'Test Produk Valid',
            'harga': 50000,
        })
        if serializer.is_valid():
            print(f"  ✅ Validation passed")
        else:
            print(f"  ❌ Unexpected error: {serializer.errors}")
            
    except Exception as e:
        print(f"❌ Error: {str(e)}")

def main():
    print("\n")
    print("╔" + "=" * 58 + "╗")
    print("║" + " " * 10 + "FASTPRINT TEST PROGRAMMER - API TESTS" + " " * 11 + "║")
    print("╚" + "=" * 58 + "╝\n")
    
    test_fetch_api()
    test_save_products()
    test_database_stats()
    test_validation()
    
    print("\n" + "=" * 60)
    print("All tests completed!")
    print("=" * 60 + "\n")

if __name__ == '__main__':
    main()
