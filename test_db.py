"""
Test script with multiple connection attempts
"""
import pymysql

print("=" * 60)
print("TESTING DIFFERENT CONNECTION METHODS")
print("=" * 60)

# Method 1: Basic connection
print("\n1. Testing basic connection...")
try:
    con = pymysql.connect(
        host="localhost",
        user="root",
        password="",
        database="cms"
    )
    print("   SUCCESS: Basic connection works!")
    con.close()
except Exception as e:
    print(f"   FAILED: {e}")

# Method 2: With charset
print("\n2. Testing connection with charset...")
try:
    con = pymysql.connect(
        host="localhost",
        user="root",
        password="",
        database="cms",
        charset='utf8mb4'
    )
    print("   SUCCESS: Connection with charset works!")
    
    # Test query
    cur = con.cursor()
    cur.execute("SELECT COUNT(*) as count FROM users")
    result = cur.fetchone()
    print(f"   SUCCESS: Found {result[0]} users in database")
    cur.close()
    con.close()
except Exception as e:
    print(f"   FAILED: {e}")

# Method 3: With port specified
print("\n3. Testing connection with port 3306...")
try:
    con = pymysql.connect(
        host="localhost",
        port=3306,
        user="root",
        password="",
        database="cms",
        charset='utf8mb4'
    )
    print("   SUCCESS: Connection with port works!")
    con.close()
except Exception as e:
    print(f"   FAILED: {e}")

# Method 4: With port 3307 (XAMPP MariaDB default)
print("\n4. Testing connection with port 3307 (XAMPP MariaDB)...")
try:
    con = pymysql.connect(
        host="localhost",
        port=3307,
        user="root",
        password="",
        database="cms",
        charset='utf8mb4'
    )
    print("   SUCCESS: Connection with port 3307 works!")
    
    # Test full signup flow
    cur = con.cursor()
    test_email = "quick_test@example.com"
    
    # Clean up if exists
    cur.execute("DELETE FROM users WHERE email=%s", (test_email,))
    con.commit()
    
    # Insert test user
    from werkzeug.security import generate_password_hash
    hashed_pw = generate_password_hash("test123")
    cur.execute(
        "INSERT INTO users (name, email, password, phone, role) VALUES (%s, %s, %s, %s, %s)",
        ("Test User", test_email, hashed_pw, "1234567890", "patient")
    )
    con.commit()
    user_id = cur.lastrowid
    print(f"   SUCCESS: Created test user with ID: {user_id}")
    
    # Clean up
    cur.execute("DELETE FROM users WHERE email=%s", (test_email,))
    con.commit()
    print("   SUCCESS: Cleaned up test user")
    
    cur.close()
    con.close()
except Exception as e:
    print(f"   FAILED: {e}")

print("\n" + "=" * 60)
print("RECOMMENDATION:")
print("=" * 60)
print("If method 2 or 3 worked, your database is on port 3306")
print("If method 4 worked, your database is on port 3307 (XAMPP)")
print("\nUpdate app.py get_db_connection() with the working configuration")
