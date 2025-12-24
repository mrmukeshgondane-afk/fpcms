"""
Create proper doctor-dashboard.html from the backup
"""
import re

# Read the backup file
with open(r'c:\Users\HP\Desktop\CMS\template\doctor-dashboard-backup.html', 'r', encoding='utf-8') as f:
    content = f.read()

# 1. Change title
content = content.replace(
    '<title>Appointments - Rajgeet Multispecialist Hospital</title>',
    '<title>Doctor Dashboard - Rajgeet Multispecialist Hospital</title>'
)

# 2. Change active menu item
content = content.replace(
    '<li><a href="{{ url_for(\'doctor_dashboard\') }}"><i class="fas fa-th-large"></i> <span>Dashboard</span></a></li>',
    '<li><a href="{{ url_for(\'doctor_dashboard\') }}" class="active"><i class="fas fa-th-large"></i> <span>Dashboard</span></a></li>'
)
content = content.replace(
    '<li><a href="{{ url_for(\'doctor_appointments\') }}" class="active">',
    '<li><a href="{{ url_for(\'doctor_appointments\') }}">'
)

# 3. Change header
content = content.replace(
    '<h2>Appointments Management</h2>',
    '<h2>Doctor Dashboard</h2>'
)

# 4. Add Chart.js script tag in head
content = content.replace(
    '<link rel="stylesheet" href="static/css/style.css">',
    '<link rel="stylesheet" href="static/css/style.css">\n    <script src="https://cdn.jsdelivr.net/npm/chart.js"></script>'
)

# 5. Replace the appointments table section with dashboard content
appointments_section_start = content.find('<div class="recent-grid">')
appointments_section_end = content.find('</div>\n        </div>\n    </div>\n\n    <script src="assets/js/main.js"></script>')

if appointments_section_start != -1 and appointments_section_end != -1:
    dashboard_content = '''
            <!-- Overview Cards -->
            <div class="cards-grid">
                <div class="card blue">
                    <div class="card-icon"><i class="fas fa-users"></i></div>
                    <div class="card-info">
                        <h3>1,250</h3>
                        <p>Total Patients</p>
                    </div>
                </div>
                <div class="card green">
                    <div class="card-icon"><i class="fas fa-calendar-check"></i></div>
                    <div class="card-info">
                        <h3>42</h3>
                        <p>Today's Appointments</p>
                    </div>
                </div>
                <div class="card orange">
                    <div class="card-icon"><i class="fas fa-procedures"></i></div>
                    <div class="card-info">
                        <h3>15</h3>
                        <p>Surgeries</p>
                    </div>
                </div>
                <div class="card red">
                    <div class="card-icon"><i class="fas fa-dollar-sign"></i></div>
                    <div class="card-info">
                        <h3>$12k</h3>
                        <p>Monthly Earnings</p>
                    </div>
                </div>
            </div>

            <!-- Charts Section -->
            <div class="recent-grid" style="margin-bottom: 30px;">
                <div class="table-card">
                    <div class="table-header">
                        <h3>Patient Statistics</h3>
                    </div>
                    <canvas id="patientChart" style="max-height: 300px;"></canvas>
                </div>
            </div>

            <!-- Recent Appointments -->
            <div class="recent-grid">
                <div class="table-card">
                    <div class="table-header">
                        <h3>Today's Appointments</h3>
                        <button id="export-btn" class="btn btn-primary" style="padding: 10px 24px; font-size: 0.9rem;">
                            <i class="fas fa-download"></i> Export
                        </button>
                    </div>
                    <table>
                        <thead>
                            <tr>
                                <th>Patient Name</th>
                                <th>Problem</th>
                                <th>Time</th>
                                <th>Status</th>
                                <th>Action</th>
                            </tr>
                        </thead>
                        <tbody>
                            <tr>
                                <td>John Doe</td>
                                <td>Fever & Flu</td>
                                <td>09:00 AM</td>
                                <td><span class="status pending">Pending</span></td>
                                <td><i class="fas fa-eye" style="color: var(--primary-light); cursor: pointer;"></i></td>
                            </tr>
                            <tr>
                                <td>Sarah Smith</td>
                                <td>Checkup</td>
                                <td>10:30 AM</td>
                                <td><span class="status approved">Approved</span></td>
                                <td><i class="fas fa-eye" style="color: var(--primary-light); cursor: pointer;"></i></td>
                            </tr>
                            <tr>
                                <td>Mike Johnson</td>
                                <td>Dental</td>
                                <td>11:45 AM</td>
                                <td><span class="status rejected">Cancelled</span></td>
                                <td><i class="fas fa-eye" style="color: var(--primary-light); cursor: pointer;"></i></td>
                            </tr>
                            <tr>
                                <td>Emily Davis</td>
                                <td>Eye Test</td>
                                <td>02:15 PM</td>
                                <td><span class="status approved">Approved</span></td>
                                <td><i class="fas fa-eye" style="color: var(--primary-light); cursor: pointer;"></i></td>
                            </tr>
                        </tbody>
                    </table>
                </div>
            </div>
'''
    content = content[:appointments_section_start] + dashboard_content + content[appointments_section_end:]

# 6. Add chart initialization script
content = content.replace(
    '<script src="assets/js/main.js"></script>',
    '''<script src="assets/js/main.js"></script>
    <script>
        // Initialize Chart
        const ctx = document.getElementById('patientChart').getContext('2d');
        new Chart(ctx, {
            type: 'line',
            data: {
                labels: ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun'],
                datasets: [{
                    label: 'New Patients',
                    data: [65, 59, 80, 81, 56, 75],
                    borderColor: '#3b82f6',
                    backgroundColor: 'rgba(59, 130, 246, 0.1)',
                    tension: 0.4,
                    fill: true
                }]
            },
            options: {
                responsive: true,
                maintainAspectRatio: false,
                plugins: {
                    legend: {
                        labels: { color: '#e2e8f0' }
                    }
                },
                scales: {
                    y: {
                        ticks: { color: '#94a3b8' },
                        grid: { color: 'rgba(255, 255, 255, 0.05)' }
                    },
                    x: {
                        ticks: { color: '#94a3b8' },
                        grid: { color: 'rgba(255, 255, 255, 0.05)' }
                    }
                }
            }
        });
    </script>'''
)

# Write the new dashboard file
with open(r'c:\Users\HP\Desktop\CMS\template\doctor-dashboard.html', 'w', encoding='utf-8') as f:
    f.write(content)

print("[SUCCESS] doctor-dashboard.html created successfully!")
print("Dashboard now has:")
print("  - Proper title")
print("  - Dashboard as active menu item")
print("  - Overview cards")
print("  - Patient statistics chart")
print("  - Today's appointments table")
