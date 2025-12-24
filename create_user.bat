@echo off
echo ========================================
echo CMS Database User Setup
echo ========================================
echo.
echo This script will create a new MySQL user for your CMS application.
echo.
echo Looking for MariaDB installation...
echo.

REM Try common MariaDB installation paths
set MYSQL_PATH=""
if exist "C:\Program Files\MariaDB 11.6\bin\mysql.exe" set MYSQL_PATH="C:\Program Files\MariaDB 11.6\bin\mysql.exe"
if exist "C:\Program Files\MariaDB 11.5\bin\mysql.exe" set MYSQL_PATH="C:\Program Files\MariaDB 11.5\bin\mysql.exe"
if exist "C:\Program Files\MariaDB 11.4\bin\mysql.exe" set MYSQL_PATH="C:\Program Files\MariaDB 11.4\bin\mysql.exe"
if exist "C:\Program Files\MariaDB 10.11\bin\mysql.exe" set MYSQL_PATH="C:\Program Files\MariaDB 10.11\bin\mysql.exe"
if exist "C:\Program Files\MySQL\MySQL Server 8.0\bin\mysql.exe" set MYSQL_PATH="C:\Program Files\MySQL\MySQL Server 8.0\bin\mysql.exe"

if %MYSQL_PATH%=="" (
    echo ERROR: Could not find mysql.exe
    echo.
    echo Please run the SQL commands manually in HeidiSQL or MySQL Workbench.
    echo See STEP_BY_STEP_FIX.md for instructions.
    pause
    exit /b 1
)

echo Found MySQL at: %MYSQL_PATH%
echo.
echo Using root password: admin
echo Creating user 'cms_user'...
echo.

%MYSQL_PATH% -u root -padmin -e "CREATE USER IF NOT EXISTS 'cms_user'@'localhost' IDENTIFIED BY 'cms_password123';"
%MYSQL_PATH% -u root -padmin -e "GRANT ALL PRIVILEGES ON cms.* TO 'cms_user'@'localhost';"
%MYSQL_PATH% -u root -padmin -e "FLUSH PRIVILEGES;"

if %ERRORLEVEL% EQU 0 (
    echo.
    echo ========================================
    echo SUCCESS! User created successfully!
    echo ========================================
    echo.
    echo Now update app.py lines 97-98:
    echo   user="cms_user",
    echo   password="cms_password123",
    echo.
    echo Then run: python app.py
    echo ========================================
) else (
    echo.
    echo ERROR: Failed to create user.
    echo Please check your root password and try again.
    echo Or use HeidiSQL - see STEP_BY_STEP_FIX.md
)

echo.
pause
