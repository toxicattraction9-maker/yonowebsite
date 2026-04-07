#!/bin/bash
# Django Server Startup Script
# This script provides a reliable way to start the Django server

echo "========================================"
echo "Django Server Startup Script"
echo "========================================"

# Check if Python is available
if ! command -v python &> /dev/null; then
    echo "ERROR: Python is not installed or not in PATH"
    echo "Please install Python 3.6+ from https://python.org"
    exit 1
fi

# Check if Django is installed
if ! python -c "import django; print('Django version:', django.get_version())" &> /dev/null; then
    echo "Installing Django..."
    pip install -r requirements.txt
    if [ $? -ne 0 ]; then
        echo "ERROR: Failed to install Django"
        exit 1
    fi
fi

# Load environment variables if .env exists
if [ -f .env ]; then
    echo "Loading environment configuration..."
    export $(grep -v '^#' .env | xargs)
fi

# Run database migrations
echo "Running database migrations..."
python manage.py migrate
if [ $? -ne 0 ]; then
    echo "ERROR: Database migration failed"
    exit 1
fi

# Populate database with apps if empty
APP_COUNT=$(python manage.py shell -c "from apps.models import App; print(App.objects.count())" 2>/dev/null)
if [ "$APP_COUNT" = "0" ]; then
    echo "Populating database with apps..."
    python manage.py populate_apps
fi

# Get port from environment or default to 8000
PORT=${DJANGO_PORT:-8000}

echo "========================================"
echo "Starting Django server on port $PORT"
echo "Access at: http://localhost:$PORT/"
echo "Press Ctrl+C to stop the server"
echo "========================================"

# Start the server
python manage.py runserver 127.0.0.1:$PORT

echo "Server stopped."