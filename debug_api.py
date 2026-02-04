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
import requests
import hashlib
from datetime import datetime

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'fastprint_test.settings')
django.setup()

BASE_URL = "https://recruitment.fastprint.co.id/tes/api_tes_programmer"

# Test different username formats
def test_username_format():
    """Test different username formats based on server hints"""
    # Get server time from header first
    try:
        response = requests.get(BASE_URL, timeout=5)
        server_date_str = response.headers.get('Date', '')
        if server_date_str:
            # Parse "Mon, 02 Feb 2026 14:52:22 GMT"
            from email.utils import parsedate_to_datetime
            server_time = parsedate_to_datetime(server_date_str)
            day = server_time.day
            month = server_time.month
            year = server_time.year % 100
        else:
            now = datetime.now()
            day = now.day
            month = now.month
            year = now.year % 100
    except:
        now = datetime.now()
        day = now.day
        month = now.month
        year = now.year % 100
    
    # Test many values to find pattern - C seems to range from 00-99
    print("Testing different C values (this may take a moment)...")
    for c_value in range(20, 25):  # Start with range around 21
        username = f"tesprogrammer{day:02d}{month:02d}{year:02d}C{c_value:02d}"
        pwd_raw = f"bisacoding-{day:02d}-{month:02d}-{year:02d}"
        pwd_hash = hashlib.md5(pwd_raw.encode()).hexdigest()
        
        try:
            response = requests.post(
                BASE_URL,
                data={"username": username, "password": pwd_hash},
                timeout=5
            )
            status = response.status_code
            if status == 200:
                print(f"  ✅ Username: {username} | Status: {status}")
                return username, pwd_raw, pwd_hash
            elif status == 400:
                print(f"  ❌ Username: {username} | Status: {status} (wrong credentials)")
        except Exception as e:
            pass
    
    # If not found in range 20-24, try specific ones
    test_cases = [
        f"tesprogrammer{day:02d}{month:02d}{year:02d}C21",
        f"tesprogrammer{day:02d}{month:02d}{year:02d}C{(day + 1):02d}",
        f"tesprogrammer{day:02d}{month:02d}{year:02d}C{(month + 1):02d}",
        f"tesprogrammer{day:02d}{month:02d}{year:02d}C{(year + 1):02d}",
    ]
    
    print("Testing specific cases:")
    for username in test_cases:
        # Generate password for this username
        pwd_raw = f"bisacoding-{day:02d}-{month:02d}-{year:02d}"
        pwd_hash = hashlib.md5(pwd_raw.encode()).hexdigest()
        
        try:
            response = requests.post(
                BASE_URL,
                data={"username": username, "password": pwd_hash},
                timeout=5
            )
            status = response.status_code
            print(f"  Username: {username} | Status: {status}")
            if status == 200:
                print(f"    ✅ SUCCESS!")
                return username, pwd_raw, pwd_hash
        except Exception as e:
            print(f"  Username: {username} | Error: {str(e)}")
    
    return None, None, None

# Test different password formats
def test_password_format():
    """Test different password formats"""
    now = datetime.now()
    
    test_cases = [
        # Format 1: bisacoding-DD-MM-YY (2 digit setiap bagian)
        f"bisacoding-{now.day:02d}-{now.month:02d}-{now.year % 100:02d}",
        # Format 2: bisacoding-D-M-YY (tanpa padding)
        f"bisacoding-{now.day}-{now.month}-{now.year % 100:02d}",
        # Format 3: bisacoding-DD-MM-YYYY (4 digit tahun)
        f"bisacoding-{now.day:02d}-{now.month:02d}-{now.year}",
        # Format 4: cek dari tanggal server
    ]
    
    print("\n" + "="*70)
    print("TESTING PASSWORD FORMATS")
    print("="*70)
    
    for raw_pwd in test_cases[:3]:
        md5_pwd = hashlib.md5(raw_pwd.encode()).hexdigest()
        print(f"\nRaw:    {raw_pwd}")
        print(f"MD5:    {md5_pwd}")
        
        # Test login
        session = requests.Session()
        response = session.post(BASE_URL, data={
            "username": USERNAME,
            "password": md5_pwd
        })
        
        print(f"Status: {response.status_code}")
        print(f"Response: {response.text[:200]}")
        
        if response.status_code == 200:
            print("✅ SUCCESS! This is the correct format!")
            return raw_pwd, md5_pwd
    
    return None, None

def check_server_info():
    """Check server date/time from headers"""
    print("\n" + "="*70)
    print("CHECKING SERVER INFO")
    print("="*70)
    
    response = requests.head(BASE_URL)
    print(f"\nServer Date Header: {response.headers.get('Date')}")
    print(f"All Headers:")
    for key, value in response.headers.items():
        print(f"  {key}: {value}")
    
    # Parse server time
    if 'Date' in response.headers:
        from email.utils import parsedate_to_datetime
        try:
            server_time = parsedate_to_datetime(response.headers['Date'])
            print(f"\nServer Time: {server_time}")
            print(f"Day: {server_time.day}, Month: {server_time.month}, Year: {server_time.year}")
        except:
            pass

def test_with_server_date():
    """Test using actual server date"""
    print("\n" + "="*70)
    print("GETTING SERVER DATE")
    print("="*70)
    
    response = requests.head(BASE_URL)
    
    if 'Date' in response.headers:
        from email.utils import parsedate_to_datetime
        try:
            server_time = parsedate_to_datetime(response.headers['Date'])
            
            # Generate password with server date
            day = f"{server_time.day:02d}"
            month = f"{server_time.month:02d}"
            year = f"{server_time.year % 100:02d}"
            
            raw_pwd = f"bisacoding-{day}-{month}-{year}"
            md5_pwd = hashlib.md5(raw_pwd.encode()).hexdigest()
            
            print(f"\nUsing Server Date: {server_time}")
            print(f"Raw:    {raw_pwd}")
            print(f"MD5:    {md5_pwd}")
            
            # Test login
            session = requests.Session()
            response = session.post(BASE_URL, data={
                "username": USERNAME,
                "password": md5_pwd
            })
            
            print(f"Status: {response.status_code}")
            print(f"Response: {response.text}")
            
            if response.status_code == 200:
                print("✅ SUCCESS!")
                return raw_pwd, md5_pwd
        except Exception as e:
            print(f"Error: {e}")
    
    return None, None

if __name__ == '__main__':
    print("\n🔍 FastPrint API Debug Script\n")
    
    # Check server info
    check_server_info()
    
    # Test different username formats FIRST
    print("\n" + "="*70)
    print("TESTING USERNAME FORMATS")
    print("="*70)
    working_username, working_pwd_raw, working_pwd_hash = test_username_format()
    
    if working_username:
        print(f"\n✅ Found working credentials:")
        print(f"   Username: {working_username}")
        print(f"   Password Raw: {working_pwd_raw}")
        print(f"   Password MD5: {working_pwd_hash}")
    else:
        print("\n❌ No username format worked")
        # Try other approaches
        print("\nTesting password formats with original username...")
        test_password_format()
        test_with_server_date()
    
    print("\n" + "="*70)
    print("Debug complete!")
    print("="*70 + "\n")
