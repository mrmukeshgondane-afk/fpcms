#!/usr/bin/env python
"""
Insert test credentials with properly hashed passwords into the CMS database.
Run this script once to populate test users.
"""

import mysql.connector
from werkzeug.security import generate_password_hash

# Database connection
def get_db_connection():
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password="",
        database="cms"
    )

# Test credentials
test_users = [
    {
        'name': 'Dr. Rajendra',
        'email': 'rajendra@hospital.com',
        'password': 'doctor123',
        'phone': '9876543210',
        'role': 'doctor',
        'specialization': 'Cardiologist'
    },
    {
        'name': 'Dr. Johnson',
        'email': 'johnson@hospital.com',
        'password': 'doctor456',
        'phone': '9345678901',
        'role': 'doctor',
        'specialization': 'General Physician'
    },
    {
        'name': 'John Doe',
        'email': 'john@patient.com',
        'password': 'patient123',
        'phone': '9123456789',
        'role': 'patient'
    },
    {
        'name': 'Sarah Smith',
        'email': 'sarah@patient.com',
        'password': 'patient456',
        'phone': '9234567890',
        'role': 'patient'
    }
]

try:
    con = get_db_connection()
    cur = con.cursor()

    # Delete existing test users first
    cur.execute("DELETE FROM users WHERE email IN ('rajendra@hospital.com', 'johnson@hospital.com', 'john@patient.com', 'sarah@patient.com')")
    con.commit()

    print("Inserting test credentials...\n")
    
    for user in test_users:
        hashed_password = generate_password_hash(user['password'])
        
        # Insert into users table
        sql = "INSERT INTO users (name, email, password, phone, role) VALUES (%s, %s, %s, %s, %s)"
        values = (user['name'], user['email'], hashed_password, user['phone'], user['role'])
        cur.execute(sql, values)
        con.commit()
        user_id = cur.lastrowid

        # Create doctor or patient record
        if user['role'] == 'doctor':
            lic = f"LIC{user_id:06d}"
            cur.execute("""
                INSERT INTO doctors (user_id, specialization, license_number, experience_years, bio, consultation_fee)
                VALUES (%s, %s, %s, %s, %s, %s)
            """, (user_id, user['specialization'], lic, 10, f"Expert {user['specialization']}", 500.00))
        else:
            pid = f"P-{user_id:05d}"
            cur.execute("""
                INSERT INTO patients (user_id, patient_id)
                VALUES (%s, %s)
            """, (user_id, pid))
        
        con.commit()
        print(f"✓ Inserted: {user['name']} ({user['role']})")

    cur.close()
    con.close()
    
    print("\n" + "="*70)
    print("TEST CREDENTIALS - Use these to login")
    print("="*70 + "\n")
    
    print("DOCTOR ACCOUNTS:")
    print("-" * 70)
    for user in test_users:
        if user['role'] == 'doctor':
            print(f"Email: {user['email']}")
            print(f"Password: {user['password']}")
            print(f"Redirect: /doctor/dashboard")
            print()
    
    print("\nPATIENT ACCOUNTS:")
    print("-" * 70)
    for user in test_users:
        if user['role'] == 'patient':
            print(f"Email: {user['email']}")
            print(f"Password: {user['password']}")
            print(f"Redirect: /patient/dashboard")
            print()

except mysql.connector.Error as err:
    print(f"Database error: {err}")
except Exception as e:
    print(f"Error: {e}")
