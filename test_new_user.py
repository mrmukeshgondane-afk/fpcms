"""
Test script for new MySQL user
After creating cms_user, run this to verify it works
"""
import mysql.connector
from mysql.connector import Error

print("Testing connection with new user...")
print("-" * 50)

try:
    conn = mysql.connector.connect(
        host="localhost",
        user="cms_user",
        password="cms_password123",
        database="cms",
        charset='utf8mb4'
    )
    print("✓ Connection successful!")
    
    cursor = conn.cursor(dictionary=True)
    cursor.execute("SELECT COUNT(*) as count FROM users")
    result = cursor.fetchone()
    print(f"✓ Users table accessible: {result['count']} users found")
    
    cursor.close()
    conn.close()
    
    print("\n" + "=" * 50)
    print("SUCCESS! Now update app.py:")
    print("=" * 50)
    print('Line 97: user="cms_user",')
    print('Line 98: password="cms_password123",')
    print("=" * 50)
    
except Error as e:
    print(f"✗ Connection failed: {e}")
    print("\nMake sure you:")
    print("1. Created the user with the SQL commands in FIX_DATABASE_AUTH.md")
    print("2. Used the exact username and password shown")
    print("3. Granted proper privileges")

input("\nPress Enter to exit...")
