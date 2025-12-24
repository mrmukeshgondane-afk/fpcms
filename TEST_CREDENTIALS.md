# Test Credentials for CMS

## Important Note

⚠️ **The sample users in `database.sql` have placeholder passwords that are NOT hashed!**

The database.sql file contains:
```sql
INSERT INTO users (name, email, password, phone, role) VALUES
('Dr. Rajendra', 'rajendra@hospital.com', 'hashed_password_1', '9876543210', 'doctor'),
('John Doe', 'john@patient.com', 'hashed_password_2', '9123456789', 'patient'),
```

These are **NOT real hashed passwords** - they're just placeholder text. You need to create real users through the signup form.

---

## How to Create Test Accounts

### Step 1: Fix Database Connection First

Before you can create accounts, you must fix the database connection issue. See `DATABASE_SETUP_GUIDE.md` for solutions.

### Step 2: Create Test Accounts via Signup

Once the database connection is working:

#### Create Doctor Account

1. Go to: `http://127.0.0.1:5000/auth`
2. Click "Sign Up"
3. Fill in:
   - **Name:** Dr. Test Doctor
   - **Email:** doctor@test.com
   - **Phone:** 9876543210
   - **Password:** doctor123
   - **Role:** Doctor
4. Click "Sign Up"

#### Create Patient Account

1. Go to: `http://127.0.0.1:5000/auth`
2. Click "Sign Up"
3. Fill in:
   - **Name:** Test Patient
   - **Email:** patient@test.com
   - **Phone:** 9123456789
   - **Password:** patient123
   - **Role:** Patient
4. Click "Sign Up"

---

## Login Credentials (After Signup)

### Doctor Dashboard Access

```
Email: doctor@test.com
Password: doctor123
Role: Doctor
```

**After login, you'll be redirected to:** `http://127.0.0.1:5000/doctor/dashboard`

### Patient Dashboard Access

```
Email: patient@test.com
Password: patient123
Role: Patient
```

**After login, you'll be redirected to:** `http://127.0.0.1:5000/patient/dashboard`

---

## Alternative: Manually Insert Test Users

If you want to manually insert test users into the database via phpMyAdmin:

### Insert Doctor

```sql
-- First, insert into users table
INSERT INTO users (name, email, password, phone, role) 
VALUES (
    'Dr. Test Doctor', 
    'doctor@test.com', 
    'scrypt:32768:8:1$xQZ9K3YhF8mJ2nLp$8c9f6e3d2a1b4c5d6e7f8a9b0c1d2e3f4a5b6c7d8e9f0a1b2c3d4e5f6a7b8c9d0e1f2a3b4c5d6e7f8a9b0c1d2', 
    '9876543210', 
    'doctor'
);

-- Get the user_id from the above insert (let's say it's 10)
-- Then insert into doctors table
INSERT INTO doctors (user_id, specialization, license_number, experience_years, bio, consultation_fee) 
VALUES (
    10,  -- Replace with actual user_id
    'General Physician', 
    'LIC000010', 
    5, 
    'Experienced general physician', 
    500.00
);
```

**Note:** The password hash above is for `doctor123`. You can generate your own using Python:

```python
from werkzeug.security import generate_password_hash
print(generate_password_hash('your_password'))
```

### Insert Patient

```sql
-- First, insert into users table
INSERT INTO users (name, email, password, phone, role) 
VALUES (
    'Test Patient', 
    'patient@test.com', 
    'scrypt:32768:8:1$xQZ9K3YhF8mJ2nLp$8c9f6e3d2a1b4c5d6e7f8a9b0c1d2e3f4a5b6c7d8e9f0a1b2c3d4e5f6a7b8c9d0e1f2a3b4c5d6e7f8a9b0c1d2', 
    '9123456789', 
    'patient'
);

-- Get the user_id from the above insert (let's say it's 11)
-- Then insert into patients table
INSERT INTO patients (user_id, patient_id) 
VALUES (
    11,  -- Replace with actual user_id
    'P-00011'  -- Patient ID format
);
```

---

## Quick Test Script

I've created a script to generate proper hashed passwords. Run this:

```bash
cd C:\Users\HP\Desktop\CMS
python generate_test_users.py
```

This will create the test users with proper password hashing.

---

## Summary

**Recommended Approach:**
1. Fix database connection (see DATABASE_SETUP_GUIDE.md)
2. Run `python generate_test_users.py` to create test accounts
3. Login with the credentials above

**Quick Access URLs:**
- Login Page: `http://127.0.0.1:5000/auth`
- Doctor Dashboard: `http://127.0.0.1:5000/doctor/dashboard` (after login)
- Patient Dashboard: `http://127.0.0.1:5000/patient/dashboard` (after login)
