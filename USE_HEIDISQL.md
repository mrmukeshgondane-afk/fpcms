# Quick Fix - Use HeidiSQL

Since you have MariaDB with password "admin", the easiest way is to use **HeidiSQL**:

## Step 1: Open HeidiSQL

1. Press **Windows Key**
2. Type "HeidiSQL"
3. Open it

## Step 2: Connect to Database

1. Click **"New"** at the bottom left
2. Enter these settings:
   - **Network type**: MariaDB or MySQL (TCP/IP)
   - **Hostname / IP**: localhost
   - **User**: root
   - **Password**: admin
   - **Port**: 3306
3. Click **"Open"**

## Step 3: Run SQL Commands

1. Click the **"Query"** tab at the top
2. Copy and paste this:

```sql
CREATE USER IF NOT EXISTS 'cms_user'@'localhost' IDENTIFIED BY 'cms_password123';
GRANT ALL PRIVILEGES ON cms.* TO 'cms_user'@'localhost';
FLUSH PRIVILEGES;
SELECT User, Host FROM mysql.user WHERE User = 'cms_user';
```

3. Press **F9** or click the **blue play button** to execute
4. You should see "Query OK" and then a result showing the cms_user

## Step 4: Update app.py

Change lines 98-99 in `app.py`:

**FROM:**
```python
user="root",
password="admin",
```

**TO:**
```python
user="cms_user",
password="cms_password123",
```

## Step 5: Test and Run

1. Save `app.py`
2. Stop your Flask app (Ctrl+C in terminal)
3. Test connection:
   ```bash
   python test_new_user.py
   ```
4. Start Flask:
   ```bash
   python app.py
   ```
5. Try signup at http://localhost:5000/auth

**It should work now!** ✅

---

## Why This Works

- Your root user has the `auth_gssapi_client` plugin that Python can't use
- The new `cms_user` will use `mysql_native_password` which Python supports
- This is a permanent fix - you won't need to do this again
