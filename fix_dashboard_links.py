"""
Script to fix all dashboard navigation links
Converts static .html links to Flask url_for() references
"""
import os
import re

# Mapping of HTML filenames to Flask route names
ROUTE_MAP = {
    # Doctor routes
    'doctor-dashboard.html': "{{ url_for('doctor_dashboard') }}",
    'doctor-appointments.html': "{{ url_for('doctor_appointments') }}",
    'doctor-patients.html': "{{ url_for('doctor_patients') }}",
    'doctor-schedule.html': "{{ url_for('doctor_schedule') }}",
    'doctor-prescriptions.html': "{{ url_for('doctor_prescriptions') }}",
    'doctor-reports.html': "{{ url_for('doctor_reports') }}",
    'doctor-profile.html': "{{ url_for('doctor_profile') }}",
    'doctor-settings.html': "{{ url_for('doctor_settings') }}",
    
    # Patient routes
    'patient-dashboard.html': "{{ url_for('patient_dashboard') }}",
    'patient-appointments.html': "{{ url_for('patient_appointments') }}",
    'patient-book.html': "{{ url_for('patient_book') }}",
    'patient-doctors.html': "{{ url_for('patient_doctors') }}",
    'patient-history.html': "{{ url_for('patient_history') }}",
    'patient-prescriptions.html': "{{ url_for('patient_prescriptions') }}",
    'patient-profile.html': "{{ url_for('patient_profile') }}",
    'patient-settings.html': "{{ url_for('patient_settings') }}",
    
    # Auth
    'auth.html': "{{ url_for('auth_page') }}",
}

def fix_links_in_file(filepath):
    """Fix all navigation links in a single file"""
    with open(filepath, 'r', encoding='utf-8') as f:
        content = f.read()
    
    original_content = content
    changes_made = 0
    
    # Replace each static link with url_for
    for html_file, url_for_code in ROUTE_MAP.items():
        # Match href="filename.html" but not if it already has url_for
        pattern = f'href="{html_file}"'
        if pattern in content and 'url_for' not in content.split(pattern)[0].split('\n')[-1]:
            content = content.replace(f'href="{html_file}"', f'href="{url_for_code}"')
            changes_made += 1
    
    # Save if changes were made
    if content != original_content:
        with open(filepath, 'w', encoding='utf-8') as f:
            f.write(content)
        return changes_made
    return 0

def main():
    template_dir = r'c:\Users\HP\Desktop\CMS\template'
    total_changes = 0
    files_modified = 0
    
    print("Fixing dashboard navigation links...")
    print("=" * 60)
    
    for filename in os.listdir(template_dir):
        if filename.endswith('.html'):
            filepath = os.path.join(template_dir, filename)
            changes = fix_links_in_file(filepath)
            if changes > 0:
                files_modified += 1
                total_changes += changes
                print(f"[OK] {filename}: {changes} links fixed")
    
    print("=" * 60)
    print(f"Done! Modified {files_modified} files, fixed {total_changes} links")
    print("\nNow restart your Flask app and navigation should work!")

if __name__ == "__main__":
    main()
