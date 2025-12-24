import pymysql
import sys

# Fix encoding for Windows console
sys.stdout.reconfigure(encoding='utf-8') if hasattr(sys.stdout, 'reconfigure') else None

def test_connection():
    try:
        # Try connecting with auth_plugin specified
        conn = pymysql.connect(
            host="localhost",
            user="root",
            password="",
            database="cms",
            charset='utf8mb4',
            cursorclass=pymysql.cursors.DictCursor,
            auth_plugin_map={'auth_gssapi_client': 'mysql_native_password'}
        )
        print("[OK] Database connection successful!")
        
        cursor = conn.cursor()
        cursor.execute("SELECT COUNT(*) as count FROM users")
        result = cursor.fetchone()
        print(f"[OK] Users table exists with {result['count']} users")
        
        cursor.execute("SHOW TABLES")
        tables = cursor.fetchall()
        print(f"[OK] Found {len(tables)} tables in database:")
        for table in tables:
            print(f"  - {list(table.values())[0]}")
        
        cursor.close()
        conn.close()
        return True
    except pymysql.Error as e:
        print(f"[ERROR] Database connection failed: {e}")
        print("\nTroubleshooting steps:")
        print("1. Make sure MySQL/MariaDB is running")
        print("2. Check if database 'cms' exists")
        print("3. Verify root user has no password or update app.py with correct password")
        return False

if __name__ == "__main__":
    test_connection()
