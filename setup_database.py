"""
Database Setup Helper for CMS
This script helps you set up the database and verify the connection.
"""
import pymysql
import sys

def setup_database():
    """Set up the CMS database"""
    print("=" * 60)
    print("CMS Database Setup Helper")
    print("=" * 60)
    
    # Get database credentials
    print("\nPlease provide your MySQL/MariaDB credentials:")
    host = input("Host (default: localhost): ").strip() or "localhost"
    user = input("Username (default: root): ").strip() or "root"
    password = input("Password (press Enter if no password): ").strip()
    
    print("\n[1/3] Testing connection to MySQL server...")
    try:
        # Connect without specifying database
        conn = pymysql.connect(
            host=host,
            user=user,
            password=password,
            charset='utf8mb4'
        )
        print("[OK] Connected to MySQL server successfully!")
        cursor = conn.cursor()
        
        # Create database if it doesn't exist
        print("\n[2/3] Creating database 'cms' if it doesn't exist...")
        cursor.execute("CREATE DATABASE IF NOT EXISTS cms")
        cursor.execute("USE cms")
        print("[OK] Database 'cms' is ready!")
        
        # Check if tables exist
        print("\n[3/3] Checking database tables...")
        cursor.execute("SHOW TABLES")
        tables = cursor.fetchall()
        
        if len(tables) == 0:
            print("[WARNING] No tables found in database!")
            print("\nYou need to import the database schema.")
            print("Run this command in your MySQL client:")
            print(f"  mysql -u {user} -p cms < database.sql")
            print("\nOr use a tool like phpMyAdmin to import database.sql")
        else:
            print(f"[OK] Found {len(tables)} tables:")
            for table in tables:
                print(f"  - {table[0]}")
            
            # Check users table
            cursor.execute("SELECT COUNT(*) FROM users")
            user_count = cursor.fetchone()[0]
            print(f"\n[OK] Users table has {user_count} users")
        
        cursor.close()
        conn.close()
        
        # Save configuration
        print("\n" + "=" * 60)
        print("Configuration for app.py:")
        print("=" * 60)
        print(f"host=\"{host}\"")
        print(f"user=\"{user}\"")
        print(f"password=\"{password}\"")
        print(f"database=\"cms\"")
        print("\nUpdate these values in app.py get_db_connection() function")
        print("=" * 60)
        
        return True
        
    except pymysql.Error as e:
        print(f"[ERROR] Database setup failed: {e}")
        print("\nTroubleshooting:")
        print("1. Make sure MySQL/MariaDB service is running")
        print("2. Check your username and password")
        print("3. Verify the user has permission to create databases")
        return False

if __name__ == "__main__":
    setup_database()
    input("\nPress Enter to exit...")
