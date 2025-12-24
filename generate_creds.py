from werkzeug.security import generate_password_hash

# Generate hashes for test passwords
credentials = [
    {'name': 'Dr. Rajendra', 'email': 'rajendra@hospital.com', 'password': 'doctor123', 'role': 'doctor'},
    {'name': 'John Doe', 'email': 'john@patient.com', 'password': 'patient123', 'role': 'patient'},
    {'name': 'Sarah Smith', 'email': 'sarah@patient.com', 'password': 'patient456', 'role': 'patient'},
    {'name': 'Dr. Johnson', 'email': 'johnson@hospital.com', 'password': 'doctor456', 'role': 'doctor'},
]

print('='*70)
print('SAMPLE TEST CREDENTIALS FOR CMS')
print('='*70)
print()
for cred in credentials:
    print(f"Name: {cred['name']}")
    print(f"Email: {cred['email']}")
    print(f"Password: {cred['password']}")
    print(f"Role: {cred['role']}")
    print(f"Hash: {generate_password_hash(cred['password'])}")
    print('-'*70)
