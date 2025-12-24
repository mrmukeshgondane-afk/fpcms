# Step-by-Step Fix for Signup Error

## Why You're Getting This Error

When you click "Sign Up", the Flask app tries to connect to MySQL to save the user data. But your MariaDB root user has an authentication plugin (`auth_gssapi_client`) that Python can't use. **You need to create a new MySQL user first.**

## Step 1: Open HeidiSQL (or MySQL Workbench)

HeidiSQL usually comes with MariaDB installation:
- **Start Menu** → Search for "HeidiSQL"
- Or find it in: `C:\Program Files\HeidiSQL\heidisql.exe`

If you don't have HeidiSQL, use MySQL Workbench or the command line.

## Step 2: Connect to Your Database

1. Open HeidiSQL
2. Click "New" to create a session
3. Enter:
   - **Network type**: MySQL (TCP/IP)
   - **Hostname**: localhost
   - **User**: root
   - **Password**: (leave blank or enter your password)
   - **Port**: 3306
4. Click "Open"

## Step 3: Run the SQL Script

1. In HeidiSQL, click the **"Query"** tab
2. Open the file: `create_mysql_user.sql` (in your CMS folder)
3. Or copy and paste this:

```sql
CREATE USER IF NOT EXISTS 'cms_user'@'localhost' IDENTIFIED BY 'cms_password123';
GRANT ALL PRIVILEGES ON cms.* TO 'cms_user'@'localhost';
FLUSH PRIVILEGES;
```

4. Click **Execute** (or press F9)
5. You should see "Query OK" messages

## Step 4: Update app.py

Open `app.py` and find lines 97-98, change:

**FROM:**
```python
user="root",
password="",
```

**TO:**
```python
user="cms_user",
password="cms_password123",
```

## Step 5: Test the Connection

Run this in your terminal:
```bash
python test_new_user.py
```

You should see "✓ Connection successful!"

## Step 6: Restart Flask and Try Signup

1. Stop your Flask app (Ctrl+C)
2. Start it again:
   ```bash
   python app.py
   ```
3. Go to http://localhost:5000/auth
4. Try signing up again - it should work now!

## Alternative: Using Command Line

If you can't use HeidiSQL, open Command Prompt and run:

```bash
# Find mysql.exe (usually in C:\Program Files\MariaDB X.X\bin\)
cd "C:\Program Files\MariaDB 11.6\bin"

# Connect to MySQL
mysql -u root -p

# Enter password if prompted, then run:
CREATE USER 'cms_user'@'localhost' IDENTIFIED BY 'cms_password123';
GRANT ALL PRIVILEGES ON cms.* TO 'cms_user'@'localhost';
FLUSH PRIVILEGES;
exit
```

## Still Having Issues?

If you can't create the user, you might need to:
1. Check if MariaDB service is running (Services → MariaDB)
2. Verify you have admin access to MySQL
3. Or consider reinstalling MariaDB with default settings
