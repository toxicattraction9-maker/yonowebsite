# Django Server Diagnostics

This tool helps diagnose common issues that prevent a Django server from being accessible.

## Usage

Run the diagnostic script:

```bash
python diagnostics.py
```

Or on Windows, double-click `run_diagnostics.bat`

## What it checks

1. **Python Check**: Verifies Python and Django installation
2. **Django Settings Check**: Loads and validates Django settings
3. **Database Check**: Tests database connectivity
4. **Port Check**: Checks if port 8000 is free
5. **Firewall Check**: Looks for firewall rules allowing port 8000 (Windows only)
6. **Server Start Test**: Attempts to start the server briefly to check for runtime errors

## Interpreting Results

- `[OK]`: Check passed
- `[WARN]`: Warning, may not be critical
- `[FAIL]`: Check failed, likely cause of inaccessibility

## Common Fixes

- **Django not installed**: `pip install django`
- **Settings error**: Check `myproject/settings.py` for syntax errors
- **Database issue**: Run `python manage.py migrate`
- **Port in use**: Change port or free it up
- **Firewall**: Add inbound rule for port 8000 in Windows Firewall
- **Server start fails**: Check error messages for specific issues

## Troubleshooting

If the diagnostics script itself fails to run:
- Ensure Python 3.6+ is installed
- Ensure you're in the correct directory (where manage.py is)
- Check for virtual environment activation