-- ================================================================
-- CLINIC MANAGEMENT SYSTEM - DATABASE SCHEMA & QUERIES
-- Rajgeet Multispecialist Hospital CMS
-- ================================================================

-- Create Database
CREATE DATABASE IF NOT EXISTS cms;
USE cms;

-- ================================================================
-- 1. USERS TABLE (Base for both Doctors and Patients)
-- ================================================================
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

-- ================================================================
-- 2. DOCTORS TABLE
-- ================================================================
CREATE TABLE IF NOT EXISTS doctors (
    id INT PRIMARY KEY AUTO_INCREMENT,
    user_id INT NOT NULL UNIQUE,
    specialization VARCHAR(100) NOT NULL,
    license_number VARCHAR(50) UNIQUE NOT NULL,
    experience_years INT,
    bio TEXT,
    availability_status ENUM('available', 'busy', 'offline') DEFAULT 'available',
    consultation_fee DECIMAL(10, 2),
    total_patients INT DEFAULT 0,
    total_surgeries INT DEFAULT 0,
    monthly_earnings DECIMAL(12, 2) DEFAULT 0,
    profile_image VARCHAR(255),
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
    FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE
);

-- ================================================================
-- 3. PATIENTS TABLE
-- ================================================================
CREATE TABLE IF NOT EXISTS patients (
    id INT PRIMARY KEY AUTO_INCREMENT,
    user_id INT NOT NULL UNIQUE,
    patient_id VARCHAR(20) UNIQUE NOT NULL,
    date_of_birth DATE,
    gender ENUM('male', 'female', 'other'),
    blood_group VARCHAR(5),
    address TEXT,
    city VARCHAR(50),
    state VARCHAR(50),
    zip_code VARCHAR(10),
    medical_history TEXT,
    allergies TEXT,
    emergency_contact VARCHAR(15),
    emergency_contact_name VARCHAR(100),
    total_appointments INT DEFAULT 0,
    total_prescriptions INT DEFAULT 0,
    total_doctors_visited INT DEFAULT 0,
    profile_image VARCHAR(255),
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
    FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE
);

-- ================================================================
-- 4. APPOINTMENTS TABLE
-- ================================================================
CREATE TABLE IF NOT EXISTS appointments (
    id INT PRIMARY KEY AUTO_INCREMENT,
    appointment_id VARCHAR(20) UNIQUE NOT NULL,
    patient_id INT NOT NULL,
    doctor_id INT NOT NULL,
    appointment_date DATE NOT NULL,
    appointment_time TIME NOT NULL,
    problem_description TEXT,
    notes TEXT,
    status ENUM('pending', 'approved', 'completed', 'cancelled', 'rescheduled') DEFAULT 'pending',
    consultation_type ENUM('online', 'offline') DEFAULT 'offline',
    consultation_fee DECIMAL(10, 2),
    payment_status ENUM('pending', 'paid', 'failed') DEFAULT 'pending',
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
    FOREIGN KEY (patient_id) REFERENCES patients(id) ON DELETE CASCADE,
    FOREIGN KEY (doctor_id) REFERENCES doctors(id) ON DELETE CASCADE,
    INDEX idx_patient (patient_id),
    INDEX idx_doctor (doctor_id),
    INDEX idx_date (appointment_date)
);

-- ================================================================
-- 5. PRESCRIPTIONS TABLE
-- ================================================================
CREATE TABLE IF NOT EXISTS prescriptions (
    id INT PRIMARY KEY AUTO_INCREMENT,
    prescription_id VARCHAR(20) UNIQUE NOT NULL,
    appointment_id INT NOT NULL,
    patient_id INT NOT NULL,
    doctor_id INT NOT NULL,
    medication_name VARCHAR(100) NOT NULL,
    dosage VARCHAR(100) NOT NULL,
    frequency VARCHAR(50) NOT NULL,
    duration VARCHAR(50) NOT NULL,
    instructions TEXT,
    side_effects TEXT,
    start_date DATE,
    end_date DATE,
    status ENUM('active', 'inactive', 'completed') DEFAULT 'active',
    notes TEXT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
    FOREIGN KEY (appointment_id) REFERENCES appointments(id) ON DELETE CASCADE,
    FOREIGN KEY (patient_id) REFERENCES patients(id) ON DELETE CASCADE,
    FOREIGN KEY (doctor_id) REFERENCES doctors(id) ON DELETE CASCADE,
    INDEX idx_patient (patient_id),
    INDEX idx_doctor (doctor_id)
);

-- ================================================================
-- 6. MEDICAL HISTORY TABLE
-- ================================================================
CREATE TABLE IF NOT EXISTS medical_history (
    id INT PRIMARY KEY AUTO_INCREMENT,
    patient_id INT NOT NULL,
    doctor_id INT NOT NULL,
    appointment_id INT,
    condition_name VARCHAR(100) NOT NULL,
    diagnosis TEXT,
    treatment_given TEXT,
    treatment_outcome TEXT,
    visit_date DATE,
    notes TEXT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
    FOREIGN KEY (patient_id) REFERENCES patients(id) ON DELETE CASCADE,
    FOREIGN KEY (doctor_id) REFERENCES doctors(id) ON DELETE CASCADE,
    FOREIGN KEY (appointment_id) REFERENCES appointments(id) ON DELETE SET NULL,
    INDEX idx_patient (patient_id),
    INDEX idx_date (visit_date)
);

-- ================================================================
-- 7. DOCTOR SCHEDULE TABLE
-- ================================================================
CREATE TABLE IF NOT EXISTS doctor_schedules (
    id INT PRIMARY KEY AUTO_INCREMENT,
    doctor_id INT NOT NULL,
    day_of_week ENUM('Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday', 'Sunday'),
    start_time TIME,
    end_time TIME,
    lunch_start TIME,
    lunch_end TIME,
    is_available BOOLEAN DEFAULT TRUE,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
    FOREIGN KEY (doctor_id) REFERENCES doctors(id) ON DELETE CASCADE,
    UNIQUE KEY unique_schedule (doctor_id, day_of_week)
);

-- ================================================================
-- 8. MEDICAL REPORTS TABLE
-- ================================================================
CREATE TABLE IF NOT EXISTS medical_reports (
    id INT PRIMARY KEY AUTO_INCREMENT,
    report_id VARCHAR(20) UNIQUE NOT NULL,
    patient_id INT NOT NULL,
    doctor_id INT NOT NULL,
    appointment_id INT,
    report_type VARCHAR(100) NOT NULL,
    report_date DATE,
    findings TEXT,
    recommendations TEXT,
    attachments VARCHAR(255),
    status ENUM('pending', 'completed', 'reviewed') DEFAULT 'pending',
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
    FOREIGN KEY (patient_id) REFERENCES patients(id) ON DELETE CASCADE,
    FOREIGN KEY (doctor_id) REFERENCES doctors(id) ON DELETE CASCADE,
    FOREIGN KEY (appointment_id) REFERENCES appointments(id) ON DELETE SET NULL,
    INDEX idx_patient (patient_id),
    INDEX idx_type (report_type)
);

-- ================================================================
-- 9. PAYMENTS TABLE
-- ================================================================
CREATE TABLE IF NOT EXISTS payments (
    id INT PRIMARY KEY AUTO_INCREMENT,
    payment_id VARCHAR(20) UNIQUE NOT NULL,
    appointment_id INT NOT NULL,
    patient_id INT NOT NULL,
    amount DECIMAL(12, 2) NOT NULL,
    payment_method ENUM('cash', 'card', 'online', 'insurance') DEFAULT 'cash',
    payment_date DATETIME,
    transaction_id VARCHAR(100),
    status ENUM('pending', 'completed', 'failed', 'refunded') DEFAULT 'pending',
    notes TEXT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
    FOREIGN KEY (appointment_id) REFERENCES appointments(id) ON DELETE CASCADE,
    FOREIGN KEY (patient_id) REFERENCES patients(id) ON DELETE CASCADE,
    INDEX idx_patient (patient_id),
    INDEX idx_date (payment_date)
);

-- ================================================================
-- 10. LAB TESTS TABLE
-- ================================================================
CREATE TABLE IF NOT EXISTS lab_tests (
    id INT PRIMARY KEY AUTO_INCREMENT,
    test_id VARCHAR(20) UNIQUE NOT NULL,
    patient_id INT NOT NULL,
    doctor_id INT NOT NULL,
    appointment_id INT,
    test_name VARCHAR(100) NOT NULL,
    test_category VARCHAR(50),
    prescribed_date DATE,
    scheduled_date DATE,
    completion_date DATE,
    result_file VARCHAR(255),
    result_value VARCHAR(255),
    normal_range VARCHAR(100),
    status ENUM('pending', 'scheduled', 'completed', 'cancelled') DEFAULT 'pending',
    notes TEXT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
    FOREIGN KEY (patient_id) REFERENCES patients(id) ON DELETE CASCADE,
    FOREIGN KEY (doctor_id) REFERENCES doctors(id) ON DELETE CASCADE,
    FOREIGN KEY (appointment_id) REFERENCES appointments(id) ON DELETE SET NULL,
    INDEX idx_patient (patient_id),
    INDEX idx_status (status)
);

-- ================================================================
-- 11. ADMIN TABLE
-- ================================================================
CREATE TABLE IF NOT EXISTS admins (
    id INT PRIMARY KEY AUTO_INCREMENT,
    user_id INT NOT NULL UNIQUE,
    department VARCHAR(100),
    permissions TEXT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
    FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE
);

-- ================================================================
-- 12. AUDIT LOG TABLE
-- ================================================================
CREATE TABLE IF NOT EXISTS audit_logs (
    id INT PRIMARY KEY AUTO_INCREMENT,
    user_id INT,
    action VARCHAR(255) NOT NULL,
    table_name VARCHAR(100),
    record_id INT,
    old_value TEXT,
    new_value TEXT,
    ip_address VARCHAR(45),
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE SET NULL,
    INDEX idx_user (user_id),
    INDEX idx_date (created_at)
);

-- ================================================================
-- SAMPLE INSERT STATEMENTS FOR TESTING
-- ================================================================

-- Insert Sample Users
INSERT INTO users (name, email, password, phone, role) VALUES
('Dr. Rajendra', 'rajendra@hospital.com', 'hashed_password_1', '9876543210', 'doctor'),
('John Doe', 'john@patient.com', 'hashed_password_2', '9123456789', 'patient'),
('Sarah Smith', 'sarah@patient.com', 'hashed_password_3', '9234567890', 'patient'),
('Dr. Johnson', 'johnson@hospital.com', 'hashed_password_4', '9345678901', 'doctor'),
('Admin User', 'admin@hospital.com', 'hashed_password_5', '9456789012', 'admin');

-- Insert Sample Doctors
INSERT INTO doctors (user_id, specialization, license_number, experience_years, bio, consultation_fee, total_patients, total_surgeries, monthly_earnings) VALUES
(1, 'Cardiologist', 'LIC001234', 15, 'Expert cardiologist with 15+ years of experience', 500.00, 1250, 15, 12000.00),
(4, 'General Physician', 'LIC005678', 8, 'General physician with 8 years of experience', 300.00, 890, 0, 8500.00);

-- Insert Sample Patients
INSERT INTO patients (user_id, patient_id, date_of_birth, gender, blood_group, address, city, state, zip_code, total_appointments, total_doctors_visited) VALUES
(2, 'P-1234', '1990-05-15', 'male', 'O+', '123 Main Street', 'New York', 'NY', '10001', 2, 1),
(3, 'P-1235', '1992-08-22', 'female', 'A+', '456 Oak Avenue', 'Los Angeles', 'CA', '90001', 3, 2);

-- Insert Sample Appointments
INSERT INTO appointments (appointment_id, patient_id, doctor_id, appointment_date, appointment_time, problem_description, status, consultation_fee) VALUES
('APT001', 1, 1, '2024-12-10', '09:00:00', 'Fever & Flu', 'pending', 500.00),
('APT002', 1, 1, '2024-12-11', '10:30:00', 'Regular Checkup', 'approved', 500.00),
('APT003', 2, 1, '2024-12-12', '02:00:00', 'Chest Pain', 'approved', 500.00),
('APT004', 2, 4, '2024-12-13', '11:00:00', 'General Checkup', 'pending', 300.00);

-- Insert Sample Prescriptions
INSERT INTO prescriptions (prescription_id, appointment_id, patient_id, doctor_id, medication_name, dosage, frequency, duration, start_date, status) VALUES
('PRESC001', 1, 1, 1, 'Paracetamol', '500mg', 'Twice daily', '5 days', '2024-12-10', 'active'),
('PRESC002', 2, 1, 1, 'Aspirin', '100mg', 'Once daily', '7 days', '2024-12-11', 'active'),
('PRESC003', 3, 2, 1, 'Atorvastatin', '20mg', 'Once daily at night', '30 days', '2024-12-12', 'active');

-- Insert Sample Medical History
INSERT INTO medical_history (patient_id, doctor_id, appointment_id, condition_name, diagnosis, treatment_given, visit_date) VALUES
(1, 1, 1, 'Common Flu', 'Viral infection', 'Rest and medication', '2024-12-10'),
(1, 1, 2, 'General Checkup', 'Normal health status', 'Vitamins prescribed', '2024-12-11'),
(2, 1, 3, 'Hypertension', 'High blood pressure', 'Blood pressure medication', '2024-12-12');

-- Insert Sample Doctor Schedules
INSERT INTO doctor_schedules (doctor_id, day_of_week, start_time, end_time, lunch_start, lunch_end) VALUES
(1, 'Monday', '09:00:00', '17:00:00', '13:00:00', '14:00:00'),
(1, 'Tuesday', '09:00:00', '17:00:00', '13:00:00', '14:00:00'),
(1, 'Wednesday', '09:00:00', '17:00:00', '13:00:00', '14:00:00'),
(1, 'Thursday', '09:00:00', '17:00:00', '13:00:00', '14:00:00'),
(1, 'Friday', '09:00:00', '17:00:00', '13:00:00', '14:00:00'),
(1, 'Saturday', '10:00:00', '15:00:00', '12:00:00', '13:00:00');

-- Insert Sample Payments
INSERT INTO payments (payment_id, appointment_id, patient_id, amount, payment_method, status) VALUES
('PAY001', 1, 1, 500.00, 'card', 'pending'),
('PAY002', 2, 1, 500.00, 'online', 'completed'),
('PAY003', 3, 2, 500.00, 'card', 'completed'),
('PAY004', 4, 2, 300.00, 'cash', 'pending');

-- Insert Sample Lab Tests
INSERT INTO lab_tests (test_id, patient_id, doctor_id, appointment_id, test_name, test_category, prescribed_date, status) VALUES
('LAB001', 1, 1, 1, 'Complete Blood Count', 'Hematology', '2024-12-10', 'pending'),
('LAB002', 2, 1, 3, 'Lipid Profile', 'Biochemistry', '2024-12-12', 'scheduled');

-- Insert Sample Medical Reports
INSERT INTO medical_reports (report_id, patient_id, doctor_id, appointment_id, report_type, report_date, findings, status) VALUES
('REP001', 1, 1, 1, 'Clinical Report', '2024-12-10', 'Patient shows signs of viral infection', 'completed'),
('REP002', 2, 1, 3, 'Cardiac Report', '2024-12-12', 'Blood pressure elevated, medication recommended', 'completed');

-- ================================================================
-- USEFUL QUERY EXAMPLES
-- ================================================================

-- 1. Get Doctor Dashboard Statistics
SELECT 
    d.id,
    u.name,
    d.specialization,
    d.total_patients,
    d.total_surgeries,
    d.monthly_earnings,
    COUNT(DISTINCT a.id) as todays_appointments
FROM doctors d
JOIN users u ON d.user_id = u.id
LEFT JOIN appointments a ON d.id = a.doctor_id AND DATE(a.appointment_date) = CURDATE()
WHERE d.id = 1
GROUP BY d.id;

-- 2. Get Patient Dashboard Statistics
SELECT 
    p.id,
    u.name,
    p.patient_id,
    (SELECT COUNT(*) FROM appointments WHERE patient_id = p.id AND appointment_date >= CURDATE()) as upcoming_appointments,
    p.total_prescriptions,
    p.total_doctors_visited
FROM patients p
JOIN users u ON p.user_id = u.id
WHERE p.id = 1;

-- 3. Get Doctor's Today's Appointments
SELECT 
    a.appointment_id,
    pat.patient_id,
    u_pat.name as patient_name,
    a.appointment_time,
    a.problem_description,
    a.status
FROM appointments a
JOIN patients pat ON a.patient_id = pat.id
JOIN users u_pat ON pat.user_id = u_pat.id
WHERE a.doctor_id = 1 AND DATE(a.appointment_date) = CURDATE()
ORDER BY a.appointment_time;

-- 4. Get Patient's Upcoming Appointments
SELECT 
    a.appointment_id,
    a.appointment_date,
    a.appointment_time,
    d.id,
    u_doc.name as doctor_name,
    d.specialization,
    a.problem_description,
    a.status
FROM appointments a
JOIN doctors d ON a.doctor_id = d.id
JOIN users u_doc ON d.user_id = u_doc.id
WHERE a.patient_id = 1 AND a.appointment_date >= CURDATE()
ORDER BY a.appointment_date;

-- 5. Get Patient's Active Prescriptions
SELECT 
    p.prescription_id,
    p.medication_name,
    p.dosage,
    p.frequency,
    p.duration,
    p.start_date,
    p.end_date,
    u_doc.name as prescribed_by
FROM prescriptions p
JOIN doctors d ON p.doctor_id = d.id
JOIN users u_doc ON d.user_id = u_doc.id
WHERE p.patient_id = 1 AND p.status = 'active'
ORDER BY p.start_date DESC;

-- 6. Get Patient's Medical History
SELECT 
    mh.condition_name,
    mh.diagnosis,
    mh.treatment_given,
    mh.visit_date,
    u_doc.name as doctor_name
FROM medical_history mh
JOIN doctors d ON mh.doctor_id = d.id
JOIN users u_doc ON d.user_id = u_doc.id
WHERE mh.patient_id = 1
ORDER BY mh.visit_date DESC;

-- 7. Get Doctor's Patient List
SELECT 
    p.patient_id,
    u.name,
    p.gender,
    p.blood_group,
    p.phone,
    COUNT(DISTINCT a.id) as total_visits,
    MAX(a.appointment_date) as last_visit
FROM patients p
JOIN users u ON p.user_id = u.id
LEFT JOIN appointments a ON p.id = a.patient_id AND a.doctor_id = 1
GROUP BY p.id
ORDER BY last_visit DESC;

-- 8. Get Doctor's Schedule
SELECT 
    day_of_week,
    start_time,
    end_time,
    lunch_start,
    lunch_end
FROM doctor_schedules
WHERE doctor_id = 1
ORDER BY FIELD(day_of_week, 'Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday', 'Sunday');

-- 9. Get Payment Summary for Doctor (Monthly)
SELECT 
    DATE_FORMAT(p.payment_date, '%Y-%m') as month,
    COUNT(*) as total_payments,
    SUM(p.amount) as total_amount,
    SUM(IF(p.status = 'completed', p.amount, 0)) as completed_amount
FROM payments p
JOIN appointments a ON p.appointment_id = a.id
WHERE a.doctor_id = 1
GROUP BY DATE_FORMAT(p.payment_date, '%Y-%m')
ORDER BY month DESC;

-- 10. Get Available Doctors by Specialization
SELECT 
    d.id,
    u.name,
    d.specialization,
    d.experience_years,
    d.consultation_fee,
    d.availability_status,
    d.total_patients
FROM doctors d
JOIN users u ON d.user_id = u.id
WHERE d.specialization = 'Cardiologist' AND d.availability_status = 'available'
ORDER BY d.experience_years DESC;

-- 11. Get Doctor's Monthly Earnings Report
SELECT 
    DATE_FORMAT(a.appointment_date, '%Y-%m') as month,
    COUNT(a.id) as appointments,
    SUM(a.consultation_fee) as earnings
FROM appointments a
WHERE a.doctor_id = 1 AND a.status IN ('completed', 'approved')
GROUP BY DATE_FORMAT(a.appointment_date, '%Y-%m')
ORDER BY month DESC;

-- 12. Get Patient's Lab Tests Status
SELECT 
    test_id,
    test_name,
    test_category,
    prescribed_date,
    scheduled_date,
    completion_date,
    status,
    result_value,
    normal_range
FROM lab_tests
WHERE patient_id = 1
ORDER BY prescribed_date DESC;

-- ================================================================
-- INDEXES FOR PERFORMANCE
-- ================================================================
CREATE INDEX idx_users_email ON users(email);
CREATE INDEX idx_users_role ON users(role);
CREATE INDEX idx_appointments_status ON appointments(status);
CREATE INDEX idx_appointments_dates ON appointments(appointment_date, appointment_time);
CREATE INDEX idx_prescriptions_status ON prescriptions(status);
CREATE INDEX idx_medical_history_patient_date ON medical_history(patient_id, visit_date);
CREATE INDEX idx_payments_status ON payments(status, payment_date);
