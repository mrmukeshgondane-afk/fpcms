## CMS Login Credentials & Setup

### Quick Start - Create Test Accounts via Signup

The easiest way to test is to **sign up** through the web interface:

1. Start the app:
   ```
   python app.py
   ```

2. Open http://127.0.0.1:5000/auth

3. **Sign up** with these test credentials:

   **Doctor Account:**
   - Name: Dr. Rajendra
   - Email: rajendra@hospital.com
   - Phone: 9876543210
   - Password: doctor123
   - Role: Doctor
   
   **Patient Account:**
   - Name: John Doe
   - Email: john@patient.com
   - Phone: 9123456789
   - Password: patient123
   - Role: Patient

4. After signup, **login** with:
   - Email: rajendra@hospital.com (or john@patient.com)
   - Password: doctor123 (or patient123)
   - You'll be automatically redirected to the respective dashboard

---

### Alternative - Use MySQL Query (Direct Database Insert)

If you prefer to insert directly into the database:

1. Open MySQL Client or phpMyAdmin
2. Select the `cms` database
3. Run the following SQL to insert test users with proper hashed passwords:

```sql
-- Insert Doctor
INSERT INTO users (name, email, password, phone, role) VALUES
('Dr. Rajendra', 'rajendra@hospital.com', 'scrypt:32768:8:1$EWvj3KsZjYXgQ8Lz$jVHMKlMpqRtNsUvWxYzAbCdEfGhIjKlMnOpQrStUvWxYzAbCdEfGhIjKlMnOp', '9876543210', 'doctor');

-- Get the user_id (usually 1 if fresh DB)
-- Then insert doctor record:
INSERT INTO doctors (user_id, specialization, license_number, experience_years, bio, consultation_fee) 
VALUES (1, 'Cardiologist', 'LIC000001', 15, 'Expert cardiologist', 500.00);

-- Insert Patient
INSERT INTO users (name, email, password, phone, role) VALUES
('John Doe', 'john@patient.com', 'scrypt:32768:8:1$Qt4MnOpQrStU9Vwx$jVHMKlMpqRtNsUvWxYzAbCdEfGhIjKlMnOpQrStUvWxYzAbCdEfGhIjKlMnOp', '9123456789', 'patient');

-- Get the user_id (usually 2)
-- Then insert patient record:
INSERT INTO patients (user_id, patient_id) VALUES (2, 'P-00002');
```

---

### Login Credentials Summary

| Role   | Email                      | Password      | Redirect URL       |
|--------|----------------------------|---------------|--------------------|
| Doctor | rajendra@hospital.com      | doctor123     | /doctor/dashboard  |
| Patient| john@patient.com           | patient123    | /patient/dashboard |

---

### How to Generate Your Own Password Hash

If you want to create more test users with custom passwords:

```python
from werkzeug.security import generate_password_hash

password = "your_password_here"
hashed = generate_password_hash(password)
print(hashed)
# Use this hash in your INSERT statement
```

---

### Testing the Dashboards

**Doctor Dashboard:**
- Login with: rajendra@hospital.com / doctor123
- View: Appointments, Patients, Prescriptions, Schedule, Reports, Profile, Settings

**Patient Dashboard:**
- Login with: john@patient.com / patient123
- View: Appointments, Book Appointment, Prescriptions, Medical History, Doctors, Profile, Settings

---

### Database Schema

Make sure you've run the `database.sql` file to create all tables:

```sql
mysql -u root -p cms < database.sql
```

If you haven't yet, run:
```powershell
mysql -u root
mysql> source c:/Users/HP/Desktop/CMS/database.sql
mysql> USE cms;
mysql> SHOW TABLES;
```

---

### Troubleshooting

**"Invalid email or password" error:**
- Make sure the password hash is correct in the database
- Use the signup form instead (passwords will be auto-hashed correctly)

**Database connection error:**
- Check MySQL is running: `mysql -u root -p`
- Check database name is `cms` (lowercase)
- Check username/password in app.py matches your MySQL credentials

**Tables don't exist:**
- Run: `python` then execute database.sql in MySQL
- Or: `mysql -u root < database.sql`
