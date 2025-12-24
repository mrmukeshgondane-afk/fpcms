#!/usr/bin/env python
"""
Check existing users in the CMS database
"""

import mysql.connector

try:
    con = mysql.connector.connect(
        host="localhost",
        user="root",
        password="",
        database="cms"
    )
    cur = con.cursor(dictionary=True)
    
    # Get all users
    cur.execute("SELECT id, name, email, phone, role, created_at FROM users")
    users = cur.fetchall()
    
    if users:
        print("="*80)
        print("EXISTING USERS IN DATABASE")
        print("="*80)
        print()
        
        for user in users:
            print(f"ID: {user['id']}")
            print(f"Name: {user['name']}")
            print(f"Email: {user['email']}")
            print(f"Phone: {user['phone']}")
            print(f"Role: {user['role']}")
            print(f"Created: {user['created_at']}")
            print("-" * 80)
        
        print("\n" + "="*80)
        print("CREDENTIALS TO LOGIN")
        print("="*80)
        print()
        
        doctors = [u for u in users if u['role'] == 'doctor']
        patients = [u for u in users if u['role'] == 'patient']
        
        if doctors:
            print("DOCTORS:")
            for doc in doctors:
                print(f"  Email: {doc['email']}")
                print(f"  Password: (Use signup form or check database)")
                print(f"  Dashboard: /doctor/dashboard")
                print()
        
        if patients:
            print("\nPATIENTS:")
            for pat in patients:
                print(f"  Email: {pat['email']}")
                print(f"  Password: (Use signup form or check database)")
                print(f"  Dashboard: /patient/dashboard")
                print()
    else:
        print("No users found in database. Please signup first!")
        print("\n1. Start the app: python app.py")
        print("2. Open: http://127.0.0.1:5000/auth")
        print("3. Click Sign Up and create an account")
    
    # Get doctor and patient counts
    cur.execute("SELECT COUNT(*) as count FROM doctors")
    doctor_count = cur.fetchone()['count']
    
    cur.execute("SELECT COUNT(*) as count FROM patients")
    patient_count = cur.fetchone()['count']
    
    print("\n" + "="*80)
    print("DATABASE SUMMARY")
    print("="*80)
    print(f"Total Users: {len(users)}")
    print(f"Doctors: {doctor_count}")
    print(f"Patients: {patient_count}")
    
    cur.close()
    con.close()

except mysql.connector.Error as err:
    print(f"Database Error: {err}")
    print("\nMake sure:")
    print("1. MySQL is running")
    print("2. Database 'cms' exists")
    print("3. Username/password is correct (root / empty)")
except Exception as e:
    print(f"Error: {e}")
