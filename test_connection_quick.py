"""
Quick test to verify mysql-connector-python works with your database
"""
import mysql.connector
from mysql.connector import Error

try:
    conn = mysql.connector.connect(
        host="localhost",
        user="root",
        password="",
        database="cms",
        charset='utf8mb4'
    )
    print("[SUCCESS] Database connection working!")
    
    cursor = conn.cursor(dictionary=True)
    cursor.execute("SELECT COUNT(*) as count FROM users")
    result = cursor.fetchone()
    print(f"[SUCCESS] Users table has {result['count']} users")
    
    cursor.execute("SHOW TABLES")
    tables = cursor.fetchall()
    print(f"[SUCCESS] Found {len(tables)} tables in database")
    
    cursor.close()
    conn.close()
    
    print("\n✓ All tests passed! Your app should work now.")
    print("Run: python app.py")
    
except Error as e:
    print(f"[ERROR] {e}")
    print("\nMake sure:")
    print("1. MySQL/MariaDB is running")
    print("2. Database 'cms' exists")
    print("3. Tables are created (run database.sql)")
