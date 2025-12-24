# CMS Authentication Fix - Quick Start Guide

## What Was Wrong?

1. **JavaScript was blocking form submissions** - Your signup and login forms never reached the Flask server
2. **Hardcoded demo credentials** - Login was using fake credentials instead of checking the database
3. **Database connection issues** - MySQL authentication plugin problems

## What I Fixed

### ✅ Files Modified:
- `assets/js/main.js` - Removed form interception
- `app.py` - Improved database connection handling  
- `template/auth.html` - Added flash message display

## How to Test

### Step 1: Setup Database
```bash
python setup_database.py
```
Follow the prompts to configure your database connection.

### Step 2: Import Database Schema (if needed)
If you haven't already, import the schema:
```bash
# Using MySQL command line
mysql -u root -p cms < database.sql

# Or use phpMyAdmin/MySQL Workbench to import database.sql
```

### Step 3: Update app.py
If your MySQL has a password, update line 100 in `app.py`:
```python
password="your_password_here",
```

### Step 4: Run the App
```bash
python app.py
```

### Step 5: Test Signup
1. Go to http://localhost:5000/auth
2. Click "Sign Up"
3. Fill in the form:
   - Name: Test User
   - Email: test@example.com
   - Phone: 1234567890
   - Password: password123
   - Role: patient
4. Click "Sign Up"
5. You should see a green success message

### Step 6: Verify Database
Check that the user was created:
```sql
SELECT * FROM users WHERE email = 'test@example.com';
```

### Step 7: Test Login
1. Use the credentials you just created
2. You should be redirected to the patient dashboard

## Troubleshooting

**If you get database connection errors:**
- Run `setup_database.py` to check your configuration
- Make sure MySQL/MariaDB service is running
- Check Services (Win + R → `services.msc`) for MySQL

**If signup still doesn't work:**
- Open browser console (F12) to check for JavaScript errors
- Check Flask terminal for error messages
- Verify the database schema is imported

**If login works but signup doesn't:**
- Check Flask terminal for database errors
- Verify the `users`, `doctors`, and `patients` tables exist
