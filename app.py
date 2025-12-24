from flask import Flask, render_template, request, redirect, url_for, send_from_directory, session, flash
import os
import psycopg
from psycopg.rows import dict_row
from werkzeug.security import generate_password_hash, check_password_hash

app = Flask(__name__, template_folder='template')
# Secret key for session management (use a secure value in production)
app.secret_key = os.environ.get('FLASK_SECRET', 'dev-secret-key')

# Serve the `assets/` folder (images, custom css/js) so templates referencing
# `/assets/...` work without moving files into `static/`.
@app.route('/assets/<path:filename>')
def assets(filename):
    assets_dir = os.path.join(app.root_path)
    # send_from_directory needs the folder path relative to the project root
    return send_from_directory(os.path.join(app.root_path, 'assets'), filename)

# --- Additional page routes (render matching template files) ---
@app.route('/auth')
def auth_page():
    return render_template('auth.html')

@app.route('/doctor/appointments')
def doctor_appointments():
    return render_template('doctor-appointments.html')

@app.route('/doctor/dashboard')
def doctor_dashboard():
    return render_template('doctor-dashboard.html')

@app.route('/doctor/patients')
def doctor_patients():
    return render_template('doctor-patients.html')

@app.route('/doctor/prescriptions')
def doctor_prescriptions():
    return render_template('doctor-prescriptions.html')

@app.route('/doctor/profile')
def doctor_profile():
    return render_template('doctor-profile.html')

@app.route('/doctor/reports')
def doctor_reports():
    return render_template('doctor-reports.html')

@app.route('/doctor/schedule')
def doctor_schedule():
    return render_template('doctor-schedule.html')

@app.route('/doctor/settings')
def doctor_settings():
    return render_template('doctor-settings.html')

@app.route('/patient/appointments')
def patient_appointments():
    return render_template('patient-appointments.html')

@app.route('/patient/book')
def patient_book():
    return render_template('patient-book.html')

@app.route('/patient/dashboard')
def patient_dashboard():
    return render_template('patient-dashboard.html')

@app.route('/patient/doctors')
def patient_doctors():
    return render_template('patient-doctors.html')

@app.route('/patient/history')
def patient_history():
    return render_template('patient-history.html')

@app.route('/patient/prescriptions')
def patient_prescriptions():
    return render_template('patient-prescriptions.html')

@app.route('/patient/profile')
def patient_profile():
    return render_template('patient-profile.html')

@app.route('/patient/settings')
def patient_settings():
    return render_template('patient-settings.html')

# ---------------------------
# DATABASE CONNECTION
# ---------------------------
def get_db_connection():
    """
    Create and return a database connection.
    Uses PostgreSQL (psycopg). On Render, set DATABASE_URL.
    """
    try:
        database_url = os.environ.get('DATABASE_URL')
        if database_url:
            return psycopg.connect(database_url, row_factory=dict_row, autocommit=False)

        host = os.environ.get('PGHOST', 'localhost')
        port = int(os.environ.get('PGPORT', '5432'))
        user = os.environ.get('PGUSER', 'postgres')
        password = os.environ.get('PGPASSWORD', '')
        dbname = os.environ.get('PGDATABASE', 'cms')

        return psycopg.connect(
            host=host,
            port=port,
            user=user,
            password=password,
            dbname=dbname,
            row_factory=dict_row,
            autocommit=False,
        )
    except Exception as e:
        print(f"Database connection error: {e}")
        raise

# ---------------------------
# HOME ROUTE
# ---------------------------
@app.route('/')
def home():
    return render_template("index.html")

# ---------------------------
# ABOUT PAGE
# ---------------------------
@app.route('/about')
def about_page():
    return render_template('about.html')

# ---------------------------
# FEATURES PAGE
# ---------------------------
@app.route('/features')
def features_page():
    return render_template('features.html')

# ---------------------------
# CONTACT PAGE
# ---------------------------
@app.route('/contact')
def contact_page():
    return render_template('contact.html')

# ---------------------------
# CONTACT FORM SUBMISSION
# ---------------------------
@app.route('/contact/submit', methods=['POST'])
def contact_submit():
    first_name = request.form.get('first_name')
    last_name = request.form.get('last_name')
    email = request.form.get('email')
    phone = request.form.get('phone')
    subject = request.form.get('subject')
    message = request.form.get('message')
    
    # For now, just show a success message
    # In production, store this in database or send email
    flash('Thank you for your message. We will get back to you soon!', 'success')
    return redirect(url_for('contact_page'))

# ---------------------------
# SIGNUP ROUTE
# ---------------------------
@app.route('/signup', methods=['GET', 'POST'])
def signup():
    if request.method == 'POST':
        name = request.form['name']
        email = request.form['email']
        password = request.form['password']
        phone = request.form.get('phone')
        role = request.form.get('role', 'patient')

        # Hash the password before storing
        hashed = generate_password_hash(password)

        con = get_db_connection()
        cur = con.cursor()

        try:
            sql = "INSERT INTO users (name, email, password, phone, role) VALUES (%s, %s, %s, %s, %s) RETURNING id"
            values = (name, email, hashed, phone, role)
            cur.execute(sql, values)
            user_id = cur.fetchone()['id']

            # Create corresponding doctor or patient record with minimal fields
            if role == 'doctor':
                lic = f"LIC{user_id:06d}"
                cur.execute("INSERT INTO doctors (user_id, specialization, license_number, experience_years, bio, consultation_fee) VALUES (%s, %s, %s, %s, %s, %s)",
                            (user_id, 'General', lic, 0, '', 0.00))
            else:
                # patient_id as P-<id>
                pid = f"P-{user_id:05d}"
                cur.execute("INSERT INTO patients (user_id, patient_id) VALUES (%s, %s)", (user_id, pid))
            con.commit()
        except Exception as e:
            con.rollback()
            # Likely duplicate email or constraint violation
            cur.close()
            con.close()
            flash('Signup failed: email may already be registered', 'danger')
            return redirect(url_for('auth_page'))

        cur.close()
        con.close()
        flash('Signup successful. Please log in.', 'success')
        return redirect(url_for('auth_page'))

    # The project provides a combined `auth.html` (login + signup).
    # Render that instead of a missing `signup.html` template.
    return render_template('auth.html')

# ---------------------------
# LOGIN ROUTE
# ---------------------------
@app.route('/login', methods=['GET', 'POST'])
def login():
    msg = ""
    if request.method == 'POST':
        email = request.form['email']
        password = request.form['password']
        con = get_db_connection()
        cur = con.cursor()

        sql = "SELECT id, name, email, password, role FROM users WHERE email=%s"
        cur.execute(sql, (email,))
        user = cur.fetchone()

        if user and check_password_hash(user['password'], password):
            # login success - set session and redirect based on role
            session['user_id'] = user['id']
            session['user_name'] = user['name']
            session['role'] = user['role']
            cur.close()
            con.close()
            if user['role'] == 'doctor':
                return redirect(url_for('doctor_dashboard'))
            else:
                return redirect(url_for('patient_dashboard'))
        else:
            msg = "Invalid email or password"
            cur.close()
            con.close()

    # Render the combined auth page (login form is present there)
    return render_template('auth.html', message=msg)

# ---------------------------
# MAIN
# ---------------------------
if __name__ == '__main__':
    port = int(os.environ.get('PORT', '5000'))
    debug = os.environ.get('FLASK_DEBUG', '0') == '1'
    app.run(host='0.0.0.0', port=port, debug=debug)
