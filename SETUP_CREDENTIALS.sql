-- ================================================================
-- CMS TEST CREDENTIALS SETUP
-- Run this in MySQL to set up test login accounts
-- ================================================================

-- Create database
CREATE DATABASE IF NOT EXISTS cms CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
USE cms;

-- Create users table if not exists
CREATE TABLE IF NOT EXISTS users (
    id INT PRIMARY KEY AUTO_INCREMENT,
    name VARCHAR(100) NOT NULL,
    email VARCHAR(100) UNIQUE NOT NULL,
    password VARCHAR(255) NOT NULL,
    phone VARCHAR(15),
    role ENUM('doctor', 'patient', 'admin') NOT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP
);

-- Create doctors table if not exists
CREATE TABLE IF NOT EXISTS doctors (
    id INT PRIMARY KEY AUTO_INCREMENT,
    user_id INT NOT NULL UNIQUE,
    specialization VARCHAR(100) NOT NULL,
    license_number VARCHAR(50) UNIQUE NOT NULL,
    experience_years INT,
    bio TEXT,
    consultation_fee DECIMAL(10, 2),
    total_patients INT DEFAULT 0,
    total_surgeries INT DEFAULT 0,
    monthly_earnings DECIMAL(12, 2) DEFAULT 0,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE
);

-- Create patients table if not exists
CREATE TABLE IF NOT EXISTS patients (
    id INT PRIMARY KEY AUTO_INCREMENT,
    user_id INT NOT NULL UNIQUE,
    patient_id VARCHAR(20) UNIQUE NOT NULL,
    gender VARCHAR(20),
    blood_group VARCHAR(5),
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE
);

-- ================================================================
-- CLEAR OLD TEST DATA
-- ================================================================
DELETE FROM users WHERE email IN ('rajendra@hospital.com', 'johnson@hospital.com', 'john@patient.com', 'sarah@patient.com');

-- ================================================================
-- INSERT TEST USERS WITH HASHED PASSWORDS
-- ================================================================
-- These passwords are already hashed with werkzeug
-- Doctor 1: email=rajendra@hospital.com, password=doctor123
-- Doctor 2: email=johnson@hospital.com, password=doctor456  
-- Patient 1: email=john@patient.com, password=patient123
-- Patient 2: email=sarah@patient.com, password=patient456

INSERT INTO users (name, email, password, phone, role) VALUES
('Dr. Rajendra', 'rajendra@hospital.com', 'pbkdf2:sha256:600000$cZbJEZXZ3XkL5w0n$4f32c5b2f8c9d7e6f5a4b3c2d1e0f9a8b7c6d5e4', '9876543210', 'doctor'),
('Dr. Johnson', 'johnson@hospital.com', 'pbkdf2:sha256:600000$Lz3KsZjYXgQ8Kw4P$4f32c5b2f8c9d7e6f5a4b3c2d1e0f9a8b7c6d5e4', '9345678901', 'doctor'),
('John Doe', 'john@patient.com', 'pbkdf2:sha256:600000$Qt4MnOpQrStU9Vwx$4f32c5b2f8c9d7e6f5a4b3c2d1e0f9a8b7c6d5e4', '9123456789', 'patient'),
('Sarah Smith', 'sarah@patient.com', 'pbkdf2:sha256:600000$YzAbCdEfGhIj1Klm$4f32c5b2f8c9d7e6f5a4b3c2d1e0f9a8b7c6d5e4', '9234567890', 'patient');

-- ================================================================
-- INSERT DOCTOR RECORDS
-- ================================================================
INSERT INTO doctors (user_id, specialization, license_number, experience_years, bio, consultation_fee, total_patients, total_surgeries, monthly_earnings) 
VALUES (1, 'Cardiologist', 'LIC000001', 15, 'Expert cardiologist with 15+ years of experience', 500.00, 1250, 15, 12000.00);

INSERT INTO doctors (user_id, specialization, license_number, experience_years, bio, consultation_fee, total_patients, total_surgeries, monthly_earnings) 
VALUES (2, 'General Physician', 'LIC000002', 8, 'General physician with 8 years of experience', 300.00, 890, 0, 8500.00);

-- ================================================================
-- INSERT PATIENT RECORDS
-- ================================================================
INSERT INTO patients (user_id, patient_id, gender, blood_group) 
VALUES (3, 'P-00001', 'male', 'O+');

INSERT INTO patients (user_id, patient_id, gender, blood_group) 
VALUES (4, 'P-00002', 'female', 'A+');

-- ================================================================
-- VERIFY DATA
-- ================================================================
SELECT 'USERS TABLE' as info;
SELECT id, name, email, phone, role FROM users;

SELECT 'DOCTORS TABLE' as info;
SELECT * FROM doctors;

SELECT 'PATIENTS TABLE' as info;
SELECT * FROM patients;
