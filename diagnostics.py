#!/usr/bin/env python
"""
Django Server Diagnostic Tool
This script checks for common issues preventing Django server accessibility.
"""

import sys
import os
import subprocess
import platform
from pathlib import Path

def check_python():
    print("=== Python Check ===")
    print(f"Python version: {sys.version}")
    print(f"Platform: {platform.platform()}")
    try:
        import django
        print(f"Django version: {django.get_version()}")
        print("[OK] Django is installed")
    except ImportError as e:
        print(f"[FAIL] Django not found: {e}")
        return False
    return True

def check_django_settings():
    print("\n=== Django Settings Check ===")
    try:
        os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'myproject.settings')
        import django
        django.setup()
        from django.conf import settings
        print(f"[OK] Settings module loaded: {settings.SETTINGS_MODULE}")
        print(f"DEBUG: {settings.DEBUG}")
        print(f"ALLOWED_HOSTS: {settings.ALLOWED_HOSTS}")
        print(f"DATABASE: {settings.DATABASES['default']['ENGINE']}")
        return True
    except Exception as e:
        print(f"[FAIL] Failed to load Django settings: {e}")
        return False

def check_database():
    print("\n=== Database Check ===")
    try:
        from django.db import connection
        cursor = connection.cursor()
        cursor.execute("SELECT 1")
        print("[OK] Database connection successful")
        return True
    except Exception as e:
        print(f"[FAIL] Database connection failed: {e}")
        return False

def check_port(port=8000):
    print(f"\n=== Port {port} Check ===")
    try:
        if platform.system() == "Windows":
            # Use netstat on Windows
            result = subprocess.run(['netstat', '-ano'], capture_output=True, text=True)
            if f":{port} " in result.stdout:
                lines = result.stdout.split('\n')
                for line in lines:
                    if f":{port} " in line:
                        print(f"[FAIL] Port {port} is in use: {line.strip()}")
                        return False
            else:
                print(f"[OK] Port {port} is free")
                return True
        else:
            # Unix-like systems
            result = subprocess.run(['netstat', '-tlnp'], capture_output=True, text=True)
            if f":{port} " in result.stdout:
                print(f"[FAIL] Port {port} is in use")
                return False
            else:
                print(f"[OK] Port {port} is free")
                return True
    except Exception as e:
        print(f"[FAIL] Error checking port: {e}")
        return False

def check_firewall():
    print("\n=== Firewall Check ===")
    try:
        if platform.system() == "Windows":
            # Check Windows Firewall rules for port 8000
            result = subprocess.run([
                'powershell.exe', '-Command',
                "Get-NetFirewallRule | Where-Object {$_.Enabled -eq 'True' -and $_.Direction -eq 'Inbound' -and $_.LocalPort -contains '8000'} | Select-Object DisplayName"
            ], capture_output=True, text=True)
            if result.stdout.strip():
                print("[OK] Firewall rule found for port 8000:")
                print(result.stdout)
                return True
            else:
                print("[WARN] No specific firewall rule for port 8000 found")
                print("  Check if Windows Firewall is blocking the port")
                return False
        else:
            print("Firewall check not implemented for this OS")
            return True
    except Exception as e:
        print(f"[FAIL] Error checking firewall: {e}")
        return False

def test_server_start():
    print("\n=== Server Start Test ===")
    try:
        # Try to start server briefly
        process = subprocess.Popen([
            sys.executable, 'manage.py', 'runserver', '--noreload', '127.0.0.1:8000'
        ], stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)
        
        import time
        time.sleep(2)  # Wait a bit
        
        if process.poll() is None:
            print("[OK] Server started successfully (process is running)")
            process.terminate()
            process.wait()
        else:
            stdout, stderr = process.communicate()
            print("[FAIL] Server failed to start:")
            if stderr:
                print("STDERR:", stderr)
            if stdout:
                print("STDOUT:", stdout)
            return False
    except Exception as e:
        print(f"[FAIL] Error testing server start: {e}")
        return False
    return True

def main():
    print("Django Server Diagnostic Tool")
    print("=" * 40)
    
    # Change to script directory if needed
    script_dir = Path(__file__).parent
    os.chdir(script_dir)
    
    checks = [
        check_python,
        check_django_settings,
        check_database,
        check_port,
        check_firewall,
        test_server_start,
    ]
    
    results = []
    for check in checks:
        results.append(check())
    
    print("\n=== Summary ===")
    passed = sum(results)
    total = len(results)
    print(f"Passed: {passed}/{total}")
    
    if passed == total:
        print("[OK] All checks passed. Server should be accessible.")
    else:
        print("[FAIL] Some issues found. Check above for details.")

if __name__ == '__main__':
    main()