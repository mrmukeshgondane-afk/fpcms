# Database Setup Guide - Fix Signup Issue

## Problem Identified

Your MariaDB/MySQL server is configured to use the `auth_gssapi_client` authentication plugin, which is not available or properly configured. This prevents the application from connecting to the database.

## Solutions (Choose ONE)

### Solution 1: Fix MariaDB Authentication (RECOMMENDED)

1. **Open phpMyAdmin** (if using XAMPP/WAMP)
   - Go to `http://localhost/phpmyadmin`

2. **Run this SQL command:**
   ```sql
   ALTER USER 'root'@'localhost' IDENTIFIED WITH mysql_native_password BY '';
   FLUSH PRIVILEGES;
   ```

3. **Restart MySQL/MariaDB service**
   - In XAMPP: Stop and Start MySQL
   - In WAMP: Restart All Services

### Solution 2: Create New Database User

1. **Open phpMyAdmin**

2. **Go to User Accounts → Add User Account**

3. **Create new user:**
   - Username: `cms_user`
   - Host: `localhost`
   - Password: `cms_password` (or leave empty)
   - Check "Create database with same name and grant all privileges"

4. **Update `app.py` line 93:**
   ```python
   def get_db_connection():
       return pymysql.connect(
           host="localhost",
           user="cms_user",        # NEW USER
           password="cms_password", # NEW PASSWORD (or "" if empty)
           database="cms",
           charset='utf8mb4',
           cursorclass=pymysql.cursors.DictCursor
       )
   ```

### Solution 3: Use SQLite (Quick Alternative)

If you want to test the application quickly without fixing MariaDB:

1. **Install SQLite support:**
   ```bash
   pip install flask-sqlalchemy
   ```

2. I can convert the application to use SQLite instead of MySQL

## After Fixing

Once you've applied one of the solutions above, test the connection:

```bash
cd C:\Users\HP\Desktop\CMS
python test_db.py
```

You should see:
```
SUCCESS: Database connection successful!
SUCCESS: Found X tables in database
```

## Then Test Signup

1. **Start the Flask app:**
   ```bash
   python app.py
   ```

2. **Open browser:** `http://127.0.0.1:5000/auth`

3. **Try to signup:**
   - Name: Test User
   - Email: test@example.com
   - Phone: 1234567890
   - Password: test123
   - Role: Patient

4. **Check database:**
   - Open phpMyAdmin
   - Go to database `cms` → table `users`
   - You should see your new user

## Current Status

✅ Updated `app.py` to use PyMySQL (more compatible)
✅ Added charset parameter for better compatibility
❌ Cannot connect to database due to authentication plugin issue

## Next Steps

Please choose one of the solutions above and let me know which one you'd like to proceed with. I can help you implement it.
