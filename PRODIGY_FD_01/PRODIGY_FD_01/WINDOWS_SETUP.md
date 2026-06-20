# PRODIGY_FD_01 - Windows Setup & Troubleshooting Guide

## 🚀 Quick Setup for Windows

### Option 1: Automated Setup (Recommended)
```batch
setup_windows.bat
```
This will automatically:
- ✅ Check Python installation
- ✅ Create virtual environment
- ✅ Install dependencies
- ✅ Create instance directory
- ✅ Prepare for running

Then run:
```batch
python app.py
```

### Option 2: Manual Setup
```batch
# 1. Create virtual environment
python -m venv venv

# 2. Activate it
venv\Scripts\activate

# 3. Install dependencies
pip install -r requirements.txt

# 4. Create instance folder (important!)
mkdir instance

# 5. Run the app
python app.py
```

---

## 🔧 Fixing SQLAlchemy Database Error

### Error Message:
```
sqlalchemy.exc.OperationalError: (sqlite3.OperationalError) unable to open database file
```

### Root Cause:
The `instance` directory doesn't exist or SQLAlchemy can't write to it.

### Solution 1: Create Instance Directory Manually
```batch
# In PowerShell or Command Prompt
mkdir instance
python app.py
```

### Solution 2: Delete and Recreate Everything
```batch
# Delete virtual environment
rmdir /s venv

# Delete instance directory
rmdir /s instance

# Delete pycache
rmdir /s __pycache__

# Delete database file
del instance\users.db

# Start fresh
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
mkdir instance
python app.py
```

### Solution 3: Run Setup Script
```batch
setup_windows.bat
python app.py
```

---

## ✅ Verification Steps

After setup, verify everything works:

```batch
# 1. Activate virtual environment
venv\Scripts\activate

# 2. Run the app
python app.py
```

You should see:
```
📦 Database: sqlite:///c:\users\...\PRODIGY_FD_01\instance\users.db
✅ Database ready
🚀 Starting PRODIGY_FD_01
📍 Running on: http://127.0.0.1:5000
🔧 Debug mode: True
```

---

## 🐛 Common Issues & Fixes

### Issue 1: "Python not found" or "python: command not found"
**Solution:**
- Install Python from https://www.python.org/
- During installation, **CHECK "Add Python to PATH"**
- Restart Command Prompt after installing

### Issue 2: "'venv' is not recognized"
**Solution:**
```batch
# Use full path
python -m venv venv

# Or upgrade pip first
python -m pip install --upgrade pip
```

### Issue 3: Permission denied when creating files
**Solution:**
```batch
# Run Command Prompt as Administrator:
# Right-click Command Prompt → "Run as administrator"
# Then run setup_windows.bat or commands
```

### Issue 4: Port 5000 already in use
**Solution:**
```batch
# Find process using port 5000
netstat -ano | findstr :5000

# Kill the process (replace PID with actual number)
taskkill /PID <PID> /F

# Or use different port
set PORT=5001
python app.py
```

### Issue 5: ModuleNotFoundError
**Solution:**
```batch
# Make sure virtual environment is activated (you should see (venv) in prompt)
venv\Scripts\activate

# Reinstall requirements
pip install --upgrade pip
pip install -r requirements.txt
```

### Issue 6: Database locked error
**Solution:**
```batch
# Close all running Python processes
taskkill /IM python.exe /F

# Delete and recreate database
rmdir /s instance
mkdir instance
python app.py
```

---

## 📝 What Each Setup File Does

### `setup_windows.bat`
- Automatically sets up everything for Windows
- Creates virtual environment
- Installs all dependencies
- Creates instance directory
- Verifies installation

### `setup_linux_mac.sh`
- Automated setup for Mac/Linux
- Same process as Windows but for Unix systems

### `.env.example`
- Template for environment configuration
- Copy to `.env` to customize (optional)

---

## 🎯 Expected Result

After successful setup, you should see:

1. **Virtual environment activated:**
   ```
   (venv) PS C:\Users\...\PRODIGY_FD_01>
   ```

2. **App running successfully:**
   ```
   📦 Database: sqlite:///c:\...\instance\users.db
   ✅ Database ready
   🚀 Starting PRODIGY_FD_01
   📍 Running on: http://127.0.0.1:5000
   🔧 Debug mode: True
   ```

3. **Website accessible:**
   - Open http://localhost:5000 in browser
   - You should see the home page with "Create Account" and "Sign In" buttons

---

## 📂 Folder Structure After Setup

```
PRODIGY_FD_01/
├── venv/                    # Virtual environment (created by setup)
├── instance/                # Database folder (created by setup)
│   └── users.db             # SQLite database (auto-created)
├── static/
│   └── style.css
├── templates/
│   ├── base.html
│   ├── home.html
│   ├── register.html
│   ├── login.html
│   ├── dashboard.html
│   └── error.html
├── app.py                   # Main application
├── requirements.txt         # Dependencies
├── .env.example            # Environment template
├── .gitignore              # Git ignore rules
├── setup_windows.bat       # Windows setup script
├── setup_linux_mac.sh      # Mac/Linux setup script
└── RUN_GUIDE.md            # Full documentation
```

---

## 🚨 Emergency Fixes

If nothing else works:

```batch
# Nuclear option - complete fresh start
rmdir /s venv
rmdir /s instance
rmdir /s __pycache__
del .env (if exists)

# Start completely fresh
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
python app.py
```

---

## ✨ Success Checklist

- ✅ Python installed and in PATH
- ✅ Virtual environment created
- ✅ Dependencies installed
- ✅ Instance directory exists
- ✅ Database file created
- ✅ App running on http://127.0.0.1:5000
- ✅ Can see home page
- ✅ Can create account
- ✅ Can login
- ✅ Can access dashboard

---

## 📞 Still Having Issues?

1. Check the error message carefully - it often tells you what's wrong
2. Look in the TERMINAL/CONSOLE for actual error details
3. Try the emergency "Nuclear option" above
4. Make sure you're running Command Prompt or PowerShell as Administrator
5. Check that all files are in the correct folders

Good luck! 🚀
