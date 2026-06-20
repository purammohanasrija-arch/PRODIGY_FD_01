# PRODIGY_FD_01 - Professional Full-Stack Authentication System

## 📋 Project Overview

**PRODIGY_FD_01** is a modern, production-ready Flask authentication application featuring:

- ✅ Secure user registration and login system
- ✅ Password hashing with PBKDF2-SHA256 encryption
- ✅ Protected dashboard with user sessions
- ✅ Responsive, modern UI with glassmorphism design
- ✅ Input validation and error handling
- ✅ Password strength indicator
- ✅ Accessibility features (WCAG 2.1 compliant)
- ✅ Environment configuration support
- ✅ Professional code structure

---

## 🚀 Quick Start

### Option 1: Fastest Setup (3 commands)

```bash
# 1. Navigate to project
cd PRODIGY_FD_01

# 2. Install dependencies
pip install -r requirements.txt

# 3. Run the app
python app.py
```

**Access:** http://localhost:5000

---

## 📦 Installation & Setup

### Step 1: Prerequisites

- Python 3.7 or higher
- pip (Python package manager)
- Virtual environment (recommended)

**Check Python version:**
```bash
python --version  # or python3 --version
```

### Step 2: Clone/Extract Project

```bash
cd PRODIGY_FD_01
```

### Step 3: Create Virtual Environment

**Windows:**
```bash
python -m venv venv
venv\Scripts\activate
```

**macOS/Linux:**
```bash
python3 -m venv venv
source venv/bin/activate
```

**Verify activation:** Your terminal prompt should show `(venv)` prefix

### Step 4: Install Dependencies

```bash
pip install -r requirements.txt
```

**Expected output:** Successfully installed Flask, Flask-SQLAlchemy, Flask-Login, Werkzeug, python-dotenv

### Step 5: Configure Environment (Optional)

```bash
# Copy the example environment file
cp .env.example .env

# Edit .env with your configuration (if needed)
# Default settings work for development
```

### Step 6: Initialize Database

```bash
# Option A: Automatic (happens on first run)
python app.py

# Option B: Manual initialization
flask init-db

# Option C: Reset database (clears all data)
flask reset-db
```

### Step 7: Run the Application

```bash
python app.py
```

**Expected output:**
```
 * Serving Flask app 'app'
 * Debug mode: on
 * Running on http://127.0.0.1:5000
 Press CTRL+C to quit
```

---

## 🌐 Accessing the Application

Open your web browser and navigate to:

```
http://localhost:5000
```

### Application Routes

| Route | Method | Description | Protected |
|-------|--------|-------------|-----------|
| `/` | GET | Home page | No |
| `/register` | GET, POST | User registration | No |
| `/login` | GET, POST | User login | No |
| `/dashboard` | GET | User dashboard | Yes |
| `/logout` | GET | User logout | Yes |

---

## 📝 Test & Usage

### Create an Account

1. Go to **Home** (http://localhost:5000)
2. Click **Create Account**
3. Enter:
   - Username (min 3 characters)
   - Email (valid email format)
   - Password (min 6 characters)
   - Confirm password
4. Check **Terms of Service** checkbox
5. Click **Create Account**

### Sign In

1. Go to **Sign In** (http://localhost:5000/login)
2. Enter registered email
3. Enter password
4. (Optional) Check **Keep me signed in**
5. Click **Sign In**

### Access Dashboard

After successful login, you'll be redirected to `/dashboard` showing:
- Welcome message with your username
- Account security information
- Protected content indicators
- Account details and creation date

### Sign Out

Click the **Sign Out** button to logout and return to home page.

---

## 🔒 Security Features

### Password Security
- **Hashing Algorithm:** PBKDF2-SHA256
- **Salting:** Automatic via Werkzeug
- Passwords are never stored in plain text
- Password strength indicator on registration

### Session Management
- Flask-Login manages user sessions
- Session timeout on logout
- CSRF protection ready
- Optional "Remember Me" functionality

### Input Validation
- Email format validation
- Username length requirements
- Password confirmation matching
- SQL injection prevention via SQLAlchemy ORM

### Frontend Security
- Secure form handling
- Escaped output to prevent XSS
- Accessible form validation

---

## 📁 Project Structure

```
PRODIGY_FD_01/
├── app.py                      # Main Flask application
├── requirements.txt            # Python dependencies
├── .env.example                # Environment configuration template
├── RUN_GUIDE.md               # This file
│
├── instance/
│   └── users.db               # SQLite database (auto-created)
│
├── templates/
│   ├── base.html              # Base template with navigation
│   ├── home.html              # Home/landing page
│   ├── register.html          # Registration form
│   ├── login.html             # Login form
│   ├── dashboard.html         # Protected dashboard
│   └── error.html             # Error page (404/500)
│
└── static/
    └── style.css              # Modern responsive styles
```

---

## ⚙️ Configuration

### Environment Variables

Create a `.env` file in the project root:

```bash
cp .env.example .env
```

Edit `.env` to customize:

```env
# Flask settings
FLASK_ENV=development              # development or production
SECRET_KEY=your-secret-key         # Change in production!
PORT=5000                          # Server port

# Database
DATABASE_URL=sqlite:///instance/users.db

# Security
DEBUG=True                         # False in production
```

### Database Configuration

**SQLite (Default):**
```env
DATABASE_URL=sqlite:///instance/users.db
```

**PostgreSQL:**
```bash
pip install psycopg2-binary
```
```env
DATABASE_URL=postgresql://user:password@localhost:5432/prodigy_db
```

**MySQL:**
```bash
pip install pymysql
```
```env
DATABASE_URL=mysql+pymysql://user:password@localhost:3306/prodigy_db
```

---

## 🐛 Troubleshooting

### Issue: `ModuleNotFoundError: No module named 'flask'`
**Solution:**
```bash
pip install -r requirements.txt
# or install individually:
pip install Flask Flask-SQLAlchemy Flask-Login Werkzeug python-dotenv
```

### Issue: `Address already in use` on port 5000
**Solution 1:** Stop the running Flask process
```bash
# Press Ctrl+C in the terminal running Flask
```

**Solution 2:** Use a different port
```bash
# Edit app.py line ~210 or use environment variable:
export PORT=5001
python app.py
```

### Issue: Database corruption or errors
**Solution:** Reset the database
```bash
flask reset-db
python app.py
```

Or manually:
```bash
rm instance/users.db
python app.py  # Creates a fresh database
```

### Issue: Password doesn't work after registration
**Solution:** Make sure you:
- Registered successfully (saw success flash message)
- Are using the correct email and password
- Passwords are case-sensitive
- No extra spaces in email/password

### Issue: Login page keeps redirecting
**Solution:** Check that:
- You've created an account (go to /register first)
- Flask-Login is properly installed
- Database has the user data (check instance/users.db)

### Issue: Static files (CSS) not loading
**Solution:**
```bash
# Delete __pycache__ and .flask folders
rm -rf __pycache__ .flask
python app.py
```

### Issue: Port binding error on startup
**Solution:**
```bash
# Find and kill process using port 5000
# Windows:
netstat -ano | findstr :5000
taskkill /PID <PID> /F

# macOS/Linux:
lsof -i :5000
kill -9 <PID>
```

---

## 🚢 Deployment Preparation

### For Production

1. **Security:**
   ```env
   FLASK_ENV=production
   DEBUG=False
   SECRET_KEY=<generate-strong-random-key>
   ```

2. **Use a Production WSGI Server:**
   ```bash
   pip install gunicorn
   gunicorn -w 4 -b 0.0.0.0:8000 app:app
   ```

3. **Use PostgreSQL instead of SQLite:**
   ```env
   DATABASE_URL=postgresql://user:pass@host/dbname
   ```

4. **Set up HTTPS/SSL** through your hosting provider

5. **Use environment secrets management** (don't commit .env)

### Deployment Platforms

**Heroku:**
```bash
heroku create prodigy-fd
heroku config:set SECRET_KEY=your-secret-key
git push heroku main
```

**Railway/Render/PythonAnywhere:** Similar process with platform-specific setup

---

## 📚 Code Examples

### Adding a New Route

Edit `app.py`:
```python
@app.route('/profile')
@login_required
def profile():
    return render_template('profile.html', user=current_user)
```

### Creating a New Template

Create `templates/profile.html`:
```html
{% extends "base.html" %}

{% block title %}Profile - PRODIGY{% endblock %}

{% block content %}
<h1>{{ current_user.username }}'s Profile</h1>
<!-- Your content here -->
{% endblock %}
```

### Querying Users in Database

```python
from app import User, db

# Find user by email
user = User.query.filter_by(email='user@example.com').first()

# Find user by ID
user = User.query.get(1)

# Get all users
all_users = User.query.all()

# Check password
if user and user.check_password('password123'):
    print("Password correct!")
```

---

## 🎨 Customization

### Change Brand Name
- Edit `templates/base.html` → Change "PRODIGY" to your brand
- Update `templates/home.html` → Modify hero content
- Edit `app.py` → Update docstrings and comments

### Modify Color Scheme
Edit `static/style.css`:
```css
:root {
    --primary: #667eea;      /* Main color */
    --accent: #00c6ff;       /* Highlight color */
    --success: #22c55e;      /* Success color */
    --error: #ef4444;        /* Error color */
    /* ... modify as needed ... */
}
```

### Add Custom Validation
Edit `app.py` in the `/register` or `/login` routes:
```python
# Add your custom validation logic
if user.email.endswith('@company.com') is False:
    flash('Please use your company email', 'error')
    return redirect(url_for('register'))
```

---

## 📖 API Reference

### User Model

```python
class User(UserMixin, db.Model):
    id                  # User ID (auto-incremented)
    username            # Unique username
    email               # Unique email address
    password            # Hashed password
    created_at          # Account creation timestamp

    # Methods
    set_password(password)      # Hash and set password
    check_password(password)    # Verify password
```

### Flask-Login Integration

```python
current_user            # Get currently logged-in user
current_user.is_authenticated  # Check if user is logged in
login_user(user)        # Log in a user
logout_user()           # Log out current user
@login_required         # Decorator for protected routes
```

---

## 🔄 Common Tasks

### Reset All User Data
```bash
flask reset-db
```

### Access SQLite Database Directly
```bash
sqlite3 instance/users.db
.tables                     # Show all tables
SELECT * FROM user;         # View all users
.quit                       # Exit
```

### Export User Data
```python
import json
from app import User, db

users = User.query.all()
data = [{
    'id': u.id,
    'username': u.username,
    'email': u.email,
    'created_at': str(u.created_at)
} for u in users]

with open('users.json', 'w') as f:
    json.dump(data, f, indent=2)
```

---

## 📞 Support & Help

- Check error messages in the console
- Review browser developer console (F12) for frontend errors
- Check `instance/users.db` exists and has data
- Ensure all dependencies are installed: `pip list`
- Delete temporary files: `rm -rf __pycache__ .flask`

---

## 📄 License & Credits

**PRODIGY_FD_01** - Professional Authentication System
- Built with Flask, SQLAlchemy, and Flask-Login
- Modern responsive design with glassmorphism
- Production-ready security practices

---

## 🎯 Next Steps

1. ✅ Run the application
2. ✅ Create test accounts
3. ✅ Explore the dashboard
4. ✅ Customize colors and branding
5. ✅ Deploy to production
6. ✅ Add additional features as needed

**Happy coding! 🚀**
