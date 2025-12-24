"""
Generate test users for CMS with proper password hashing
"""
import pymysql
from werkzeug.security import generate_password_hash

def create_test_users():
    """Create test doctor and patient accounts"""
    
    print("=" * 60)
    print("CREATING TEST USERS FOR CMS")
    print("=" * 60)
    
    try:
        # Connect to database
        print("\n1. Connecting to database...")
        con = pymysql.connect(
            host="localhost",
            user="root",
            password="",
            database="cms",
            charset='utf8mb4'
        )
        print("   ✓ Connected successfully")
        
        cur = con.cursor()
        
        # Test credentials
        doctor_email = "doctor@test.com"
        patient_email = "patient@test.com"
        
        # Clean up existing test users
        print("\n2. Cleaning up existing test users...")
        cur.execute("DELETE FROM users WHERE email IN (%s, %s)", (doctor_email, patient_email))
        con.commit()
        print("   ✓ Cleanup complete")
        
        # Create doctor account
        print("\n3. Creating doctor account...")
        doctor_password = generate_password_hash("doctor123")
        cur.execute(
            "INSERT INTO users (name, email, password, phone, role) VALUES (%s, %s, %s, %s, %s)",
            ("Dr. Test Doctor", doctor_email, doctor_password, "9876543210", "doctor")
        )
        con.commit()
        doctor_user_id = cur.lastrowid
        print(f"   ✓ Doctor user created (ID: {doctor_user_id})")
        
        # Create doctor profile
        license_num = f"LIC{doctor_user_id:06d}"
        cur.execute(
            "INSERT INTO doctors (user_id, specialization, license_number, experience_years, bio, consultation_fee) VALUES (%s, %s, %s, %s, %s, %s)",
            (doctor_user_id, "General Physician", license_num, 5, "Experienced general physician", 500.00)
        )
        con.commit()
        print(f"   ✓ Doctor profile created (License: {license_num})")
        
        # Create patient account
        print("\n4. Creating patient account...")
        patient_password = generate_password_hash("patient123")
        cur.execute(
            "INSERT INTO users (name, email, password, phone, role) VALUES (%s, %s, %s, %s, %s)",
            ("Test Patient", patient_email, patient_password, "9123456789", "patient")
        )
        con.commit()
        patient_user_id = cur.lastrowid
        print(f"   ✓ Patient user created (ID: {patient_user_id})")
        
        # Create patient profile
        patient_id = f"P-{patient_user_id:05d}"
        cur.execute(
            "INSERT INTO patients (user_id, patient_id) VALUES (%s, %s)",
            (patient_user_id, patient_id)
        )
        con.commit()
        print(f"   ✓ Patient profile created (Patient ID: {patient_id})")
        
        # Verify creation
        print("\n5. Verifying accounts...")
        cur.execute("SELECT id, name, email, role FROM users WHERE email IN (%s, %s)", (doctor_email, patient_email))
        users = cur.fetchall()
        for user in users:
            print(f"   ✓ {user[3].upper()}: {user[1]} ({user[2]})")
        
        cur.close()
        con.close()
        
        print("\n" + "=" * 60)
        print("SUCCESS! Test users created successfully")
        print("=" * 60)
        print("\nDOCTOR LOGIN CREDENTIALS:")
        print("  Email:    doctor@test.com")
        print("  Password: doctor123")
        print("  URL:      http://127.0.0.1:5000/auth")
        print("\nPATIENT LOGIN CREDENTIALS:")
        print("  Email:    patient@test.com")
        print("  Password: patient123")
        print("  URL:      http://127.0.0.1:5000/auth")
        print("\nNEXT STEPS:")
        print("1. Start Flask app: python app.py")
        print("2. Open browser: http://127.0.0.1:5000/auth")
        print("3. Login with credentials above")
        print("=" * 60)
        
        return True
        
    except pymysql.Error as e:
        print(f"\n✗ ERROR: {e}")
        print("\nPossible issues:")
        print("1. Database connection failed (see DATABASE_SETUP_GUIDE.md)")
        print("2. Database 'cms' does not exist")
        print("3. Tables not created (run database.sql first)")
        return False

if __name__ == "__main__":
    create_test_users()
