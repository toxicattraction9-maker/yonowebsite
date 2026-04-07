@echo off
REM Django Server Startup Script
REM This script provides a reliable way to start the Django server

echo ========================================
echo Django Server Startup Script
echo ========================================

REM Check if Python is available
python --version >nul 2>&1
if errorlevel 1 (
    echo ERROR: Python is not installed or not in PATH
    echo Please install Python 3.6+ from https://python.org
    pause
    exit /b 1
)

REM Check if Django is installed
python -c "import django; print('Django version:', django.get_version())" >nul 2>&1
if errorlevel 1 (
    echo Installing Django...
    pip install -r requirements.txt
    if errorlevel 1 (
        echo ERROR: Failed to install Django
        pause
        exit /b 1
    )
)

REM Load environment variables if .env exists
if exist .env (
    echo Loading environment configuration...
    for /f "tokens=*" %%i in (.env) do (
        set %%i 2>nul
    )
)

REM Run database migrations
echo Running database migrations...
python manage.py migrate
if errorlevel 1 (
    echo ERROR: Database migration failed
    pause
    exit /b 1
)

REM Populate database with apps if empty
python manage.py shell -c "from apps.models import App; print(f'Apps in database: {App.objects.count()}')" > temp_count.txt
set /p APP_COUNT=<temp_count.txt
del temp_count.txt
if "%APP_COUNT%"=="0" (
    echo Populating database with apps...
    python manage.py populate_apps
)

REM Get port from environment or default to 8000
if defined DJANGO_PORT (
    set PORT=%DJANGO_PORT%
) else (
    set PORT=8000
)

echo ========================================
echo Starting Django server on port %PORT%
echo Access at: http://localhost:%PORT%/
echo Press Ctrl+C to stop the server
echo ========================================

REM Start the server
python manage.py runserver 127.0.0.1:%PORT%

echo Server stopped.
pause