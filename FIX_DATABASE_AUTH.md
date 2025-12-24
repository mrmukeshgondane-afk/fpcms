# Fix for MariaDB Authentication Plugin Error

## The Problem
Your MariaDB server is using the `auth_gssapi_client` authentication plugin for the root user, which Python connectors don't support. This is a **server-side** configuration issue.

## Solution Options

### Option 1: Create a New MySQL User (RECOMMENDED)
This is the safest and easiest solution. Run these commands in your MySQL/MariaDB client:

```sql
-- Connect to MySQL/MariaDB
-- Then run these commands:

CREATE USER 'cms_user'@'localhost' IDENTIFIED BY 'cms_password123';
GRANT ALL PRIVILEGES ON cms.* TO 'cms_user'@'localhost';
FLUSH PRIVILEGES;
```

Then update `app.py` line 97-99:
```python
user="cms_user",
password="cms_password123",
```

### Option 2: Change Root User Authentication Plugin
**⚠️ WARNING: This can affect other applications using MySQL**

```sql
-- Connect to MySQL as root
ALTER USER 'root'@'localhost' IDENTIFIED WITH mysql_native_password BY '';
FLUSH PRIVILEGES;
```

### Option 3: Use MySQL Workbench or phpMyAdmin
1. Open MySQL Workbench or phpMyAdmin
2. Go to Users and Privileges
3. Create a new user: `cms_user` with password `cms_password123`
4. Grant all privileges on database `cms`
5. Update `app.py` with the new credentials

## How to Run SQL Commands

### Using Command Line:
```bash
# Find mysql.exe in your MariaDB installation folder
# Usually: C:\Program Files\MariaDB XX.X\bin\mysql.exe

mysql -u root -p
# Enter password when prompted
# Then paste the SQL commands above
```

### Using HeidiSQL (if installed with MariaDB):
1. Open HeidiSQL
2. Connect to your database
3. Click "Query" tab
4. Paste the SQL commands
5. Click Execute (F9)

## After Creating New User

Test the connection:
```bash
python test_new_user.py
```

Then restart your Flask app:
```bash
python app.py
```

## Still Having Issues?

If you can't access MySQL to create a new user, you may need to:
1. Reinstall MariaDB/MySQL with default settings
2. Or use SQLite instead (simpler but less powerful)

Let me know which option you'd like to try!
