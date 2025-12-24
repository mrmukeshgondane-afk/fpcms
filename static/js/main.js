// Auth Page Logic
function toggleFlip() {
    const container = document.getElementById('flip-container');
    container.classList.toggle('flip');
}

// Login Logic
const loginForm = document.getElementById('login-form');
if (loginForm) {
    loginForm.addEventListener('submit', (e) => {
        e.preventDefault();
        
        const email = document.getElementById('login-email').value;
        const password = document.getElementById('login-password').value;
        const role = document.getElementById('login-role').value;

        // Demo Credentials
        const doctorCreds = { email: 'doctor@demo.com', pass: 'doctor123', role: 'doctor' };
        const patientCreds = { email: 'patient@demo.com', pass: 'patient123', role: 'patient' };

        if (role === 'doctor' && email === doctorCreds.email && password === doctorCreds.pass) {
            localStorage.setItem('user', JSON.stringify({ name: 'Dr. Smith', role: 'doctor' }));
            window.location.href = 'doctor-dashboard.html';
        } else if (role === 'patient' && email === patientCreds.email && password === patientCreds.pass) {
            localStorage.setItem('user', JSON.stringify({ name: 'John Doe', role: 'patient' }));
            window.location.href = 'patient-dashboard.html';
        } else {
            alert('Invalid Credentials! Please try again.');
        }
    });
}

// Signup Logic (Simulation)
const signupForm = document.getElementById('signup-form');
if (signupForm) {
    signupForm.addEventListener('submit', (e) => {
        e.preventDefault();
        const role = document.getElementById('signup-role').value;
        const name = document.getElementById('signup-name').value;
        
        alert('Account created successfully! Please login.');
        toggleFlip();
    });
}

// Logout Logic
function logout() {
    localStorage.removeItem('user');
    window.location.href = 'index.html';
}

// Dashboard Logic
document.addEventListener('DOMContentLoaded', () => {
    // Check Auth
    const user = JSON.parse(localStorage.getItem('user'));
    const path = window.location.pathname;
    
    if ((path.includes('dashboard')) && !user) {
        window.location.href = 'auth.html';
        return;
    }

    if (user && document.getElementById('user-name')) {
        document.getElementById('user-name').innerText = user.name;
    }

    // Export Functionality
    const exportBtn = document.getElementById('export-btn');
    if (exportBtn) {
        exportBtn.addEventListener('click', () => {
            const table = document.querySelector('table');
            let csv = [];
            const rows = table.querySelectorAll('tr');
            
            for (let i = 0; i < rows.length; i++) {
                let row = [], cols = rows[i].querySelectorAll('td, th');
                for (let j = 0; j < cols.length; j++) 
                    row.push(cols[j].innerText);
                csv.push(row.join(","));        
            }

            downloadCSV(csv.join("\n"), 'appointments.csv');
        });
    }

    // Download Slip Functionality
    const downloadSlipBtn = document.getElementById('download-slip-btn');
    if (downloadSlipBtn) {
        downloadSlipBtn.addEventListener('click', () => {
            const content = `
                MediCare Clinic Appointment Slip
                --------------------------------
                Patient: ${user.name}
                Doctor: Dr. Smith
                Date: 2023-10-25
                Time: 10:00 AM
                --------------------------------
                Please arrive 15 mins early.
            `;
            const blob = new Blob([content], { type: 'text/plain' });
            const url = window.URL.createObjectURL(blob);
            const a = document.createElement('a');
            a.href = url;
            a.download = 'appointment-slip.txt';
            a.click();
        });
    }
});

function downloadCSV(csv, filename) {
    let csvFile;
    let downloadLink;

    csvFile = new Blob([csv], {type: "text/csv"});
    downloadLink = document.createElement("a");
    downloadLink.download = filename;
    downloadLink.href = window.URL.createObjectURL(csvFile);
    downloadLink.style.display = "none";
    document.body.appendChild(downloadLink);
    downloadLink.click();
}

// Simple Booking Form Handler
const bookingForm = document.getElementById('booking-form');
if (bookingForm) {
    bookingForm.addEventListener('submit', (e) => {
        e.preventDefault();
        alert('Appointment Booked Successfully!');
        bookingForm.reset();
    });
}
