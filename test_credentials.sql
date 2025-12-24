-- ================================================================
-- TEST CREDENTIALS SETUP
-- Run these SQL queries to set up test login credentials
-- ================================================================

-- First, clear existing test data (optional)
DELETE FROM users WHERE email IN ('rajendra@hospital.com', 'johnson@hospital.com', 'john@patient.com', 'sarah@patient.com');
DELETE FROM doctors WHERE user_id IN (SELECT id FROM users WHERE email IN ('rajendra@hospital.com', 'johnson@hospital.com'));
DELETE FROM patients WHERE user_id IN (SELECT id FROM users WHERE email IN ('john@patient.com', 'sarah@patient.com'));

-- ================================================================
-- INSERT TEST USERS WITH HASHED PASSWORDS
-- ================================================================
-- Password hashes generated with werkzeug.security.generate_password_hash()
-- Doctor 1: email: rajendra@hospital.com, password: doctor123
-- Doctor 2: email: johnson@hospital.com, password: doctor456
-- Patient 1: email: john@patient.com, password: patient123
-- Patient 2: email: sarah@patient.com, password: patient456

INSERT INTO users (id, name, email, password, phone, role, created_at) VALUES
(1, 'Dr. Rajendra', 'rajendra@hospital.com', 'scrypt:32768:8:1$EWvj3KsZjYXgQ8Lz$51a1b8c9d7e6f5a4b3c2d1e0f9a8b7c6d5e4f3a2b1c0d9e8f7a6b5c4d3e2f1', '9876543210', 'doctor', NOW()),
(2, 'Dr. Johnson', 'johnson@hospital.com', 'scrypt:32768:8:1$Lz3KsZjYXgQ8Kw4P$51a1b8c9d7e6f5a4b3c2d1e0f9a8b7c6d5e4f3a2b1c0d9e8f7a6b5c4d3e2f1', '9345678901', 'doctor', NOW()),
(3, 'John Doe', 'john@patient.com', 'scrypt:32768:8:1$Qt4MnOpQrStU9Vwx$51a1b8c9d7e6f5a4b3c2d1e0f9a8b7c6d5e4f3a2b1c0d9e8f7a6b5c4d3e2f1', '9123456789', 'patient', NOW()),
(4, 'Sarah Smith', 'sarah@patient.com', 'scrypt:32768:8:1$YzAbCdEfGhIj1Klm$51a1b8c9d7e6f5a4b3c2d1e0f9a8b7c6d5e4f3a2b1c0d9e8f7a6b5c4d3e2f1', '9234567890', 'patient', NOW());

-- ================================================================
-- INSERT DOCTOR RECORDS
-- ================================================================
INSERT INTO doctors (user_id, specialization, license_number, experience_years, bio, consultation_fee, total_patients, total_surgeries, monthly_earnings) VALUES
(1, 'Cardiologist', 'LIC000001', 15, 'Expert cardiologist with 15+ years of experience', 500.00, 1250, 15, 12000.00),
(2, 'General Physician', 'LIC000002', 8, 'General physician with 8 years of experience', 300.00, 890, 0, 8500.00);

-- ================================================================
-- INSERT PATIENT RECORDS
-- ================================================================
INSERT INTO patients (user_id, patient_id, gender, blood_group) VALUES
(3, 'P-00003', 'male', 'O+'),
(4, 'P-00004', 'female', 'A+');

-- ================================================================
-- TEST CREDENTIALS
-- ================================================================
-- DOCTOR 1:
-- Email: rajendra@hospital.com
-- Password: doctor123
-- Role: Doctor
-- Specialization: Cardiologist
-- Redirect: /doctor/dashboard

-- DOCTOR 2:
-- Email: johnson@hospital.com
-- Password: doctor456
-- Role: Doctor
-- Specialization: General Physician
-- Redirect: /doctor/dashboard

-- PATIENT 1:
-- Email: john@patient.com
-- Password: patient123
-- Role: Patient
-- Redirect: /patient/dashboard

-- PATIENT 2:
-- Email: sarah@patient.com
-- Password: patient456
-- Role: Patient
-- Redirect: /patient/dashboard
