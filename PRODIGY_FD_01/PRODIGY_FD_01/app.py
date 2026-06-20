"""
PRODIGY_FD_01 - Secure Authentication System
A full-stack Flask authentication application with email/password login
and "Continue with Google" OAuth.
"""

import os
import sys
import secrets
from pathlib import Path
from flask import Flask, render_template, request, redirect, url_for, flash, session
from flask_sqlalchemy import SQLAlchemy
from flask_login import LoginManager, UserMixin, login_user, logout_user, login_required, current_user
from werkzeug.security import generate_password_hash, check_password_hash
from authlib.integrations.flask_client import OAuth

# Load environment variables
try:
    from dotenv import load_dotenv
    load_dotenv()
except ImportError:
    print("⚠️  python-dotenv not installed. Using default configuration.")

# Ensure instance directory exists
instance_path = Path(__file__).parent / 'instance'
instance_path.mkdir(exist_ok=True)

# Initialize Flask app
app = Flask(__name__, instance_path=str(instance_path))

# Configuration
app.config['SECRET_KEY'] = os.getenv('SECRET_KEY', 'dev-secret-key-change-in-production')

# Database configuration with proper path handling
db_path = instance_path / 'users.db'
app.config['SQLALCHEMY_DATABASE_URI'] = f'sqlite:///{db_path}'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

print(f"📦 Database: {app.config['SQLALCHEMY_DATABASE_URI']}")

# Initialize database
try:
    db = SQLAlchemy(app)
except Exception as e:
    print(f"❌ Database initialization error: {e}")
    sys.exit(1)

# Initialize login manager
login_manager = LoginManager()
login_manager.init_app(app)
login_manager.login_view = 'login'
login_manager.login_message = 'Please log in to access this page.'
login_manager.login_message_category = 'info'

# ==================== Google OAuth ====================
GOOGLE_CLIENT_ID = os.getenv('GOOGLE_CLIENT_ID', '')
GOOGLE_CLIENT_SECRET = os.getenv('GOOGLE_CLIENT_SECRET', '')
GOOGLE_OAUTH_ENABLED = bool(GOOGLE_CLIENT_ID and GOOGLE_CLIENT_SECRET)

oauth = OAuth(app)
google = None
if GOOGLE_OAUTH_ENABLED:
    google = oauth.register(
        name='google',
        client_id=GOOGLE_CLIENT_ID,
        client_secret=GOOGLE_CLIENT_SECRET,
        server_metadata_url='https://accounts.google.com/.well-known/openid-configuration',
        client_kwargs={'scope': 'openid email profile'},
    )
else:
    print("⚠️  Google OAuth not configured — GOOGLE_CLIENT_ID / GOOGLE_CLIENT_SECRET missing from .env")
    print("   'Continue with Google' will show a setup message instead of signing users in.")


# ==================== Models ====================
class User(UserMixin, db.Model):
    """User model for authentication"""
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(100), nullable=False, unique=True)
    email = db.Column(db.String(120), nullable=False, unique=True)
    password = db.Column(db.String(255), nullable=True)  # nullable: Google-only users have no password
    google_id = db.Column(db.String(255), nullable=True, unique=True)
    avatar_url = db.Column(db.String(512), nullable=True)
    auth_provider = db.Column(db.String(20), nullable=False, default='local')  # 'local' or 'google'
    created_at = db.Column(db.DateTime, default=db.func.current_timestamp())

    def set_password(self, password):
        """Hash and set password"""
        self.password = generate_password_hash(password, method='pbkdf2:sha256')

    def check_password(self, password):
        """Check if provided password matches hash"""
        if not self.password:
            return False
        return check_password_hash(self.password, password)

    def __repr__(self):
        return f'<User {self.username}>'


@login_manager.user_loader
def load_user(user_id):
    """Load user by ID for login manager"""
    try:
        return User.query.get(int(user_id))
    except Exception:
        return None


def _unique_username(base):
    """Generate a unique username from a base string (used for Google sign-ups)"""
    base = ''.join(c for c in base if c.isalnum() or c == '_') or 'user'
    base = base[:90]
    candidate = base
    suffix = 1
    while User.query.filter_by(username=candidate).first() is not None:
        suffix += 1
        candidate = f'{base}{suffix}'
    return candidate


# ==================== Routes ====================
@app.route('/')
def home():
    """Home page"""
    if current_user.is_authenticated:
        return redirect(url_for('dashboard'))
    return render_template('home.html', google_enabled=GOOGLE_OAUTH_ENABLED)


@app.route('/register', methods=['GET', 'POST'])
def register():
    """User registration"""
    if current_user.is_authenticated:
        return redirect(url_for('dashboard'))

    if request.method == 'POST':
        username = request.form.get('username', '').strip()
        email = request.form.get('email', '').strip()
        password = request.form.get('password', '')
        confirm_password = request.form.get('confirm_password', '')

        # Validation
        if not username or len(username) < 3:
            flash('Username must be at least 3 characters long.', 'error')
            return redirect(url_for('register'))

        if not email or '@' not in email:
            flash('Please enter a valid email address.', 'error')
            return redirect(url_for('register'))

        if not password or len(password) < 6:
            flash('Password must be at least 6 characters long.', 'error')
            return redirect(url_for('register'))

        if password != confirm_password:
            flash('Passwords do not match.', 'error')
            return redirect(url_for('register'))

        # Check if user exists
        existing_user = User.query.filter_by(email=email).first()
        if existing_user:
            if existing_user.auth_provider == 'google':
                flash('That email is already registered via Google. Use "Continue with Google" to sign in.', 'error')
            else:
                flash('Email already registered. Please log in or use a different email.', 'error')
            return redirect(url_for('register'))

        existing_username = User.query.filter_by(username=username).first()
        if existing_username:
            flash('Username already taken. Please choose a different one.', 'error')
            return redirect(url_for('register'))

        # Create new user
        try:
            new_user = User(username=username, email=email, auth_provider='local')
            new_user.set_password(password)
            db.session.add(new_user)
            db.session.commit()
            flash('✅ Registration successful! Please log in.', 'success')
            return redirect(url_for('login'))
        except Exception as e:
            db.session.rollback()
            print(f"Registration error: {e}")
            flash('An error occurred during registration. Please try again.', 'error')
            return redirect(url_for('register'))

    return render_template('register.html', google_enabled=GOOGLE_OAUTH_ENABLED)


@app.route('/login', methods=['GET', 'POST'])
def login():
    """User login"""
    if current_user.is_authenticated:
        return redirect(url_for('dashboard'))

    if request.method == 'POST':
        email = request.form.get('email', '').strip()
        password = request.form.get('password', '')

        if not email or not password:
            flash('Please enter both email and password.', 'error')
            return redirect(url_for('login'))

        try:
            user = User.query.filter_by(email=email).first()

            if user and user.auth_provider == 'google' and not user.password:
                flash('This account uses Google sign-in. Use "Continue with Google" instead.', 'error')
                return redirect(url_for('login'))

            if user and user.check_password(password):
                login_user(user, remember=request.form.get('remember_me'))
                next_page = request.args.get('next')
                flash(f'✅ Welcome back, {user.username}!', 'success')
                return redirect(next_page) if next_page else redirect(url_for('dashboard'))

            flash('❌ Invalid email or password. Please try again.', 'error')
        except Exception as e:
            print(f"Login error: {e}")
            flash('An error occurred during login. Please try again.', 'error')

    return render_template('login.html', google_enabled=GOOGLE_OAUTH_ENABLED)


# ==================== Google OAuth Routes ====================
@app.route('/auth/google')
def google_auth():
    """Kick off the Google OAuth flow"""
    if current_user.is_authenticated:
        return redirect(url_for('dashboard'))

    if not GOOGLE_OAUTH_ENABLED:
        flash('Google sign-in isn\'t configured yet. Add GOOGLE_CLIENT_ID and GOOGLE_CLIENT_SECRET to your .env file — see README for setup steps.', 'info')
        return redirect(url_for('login'))

    # Random nonce, stored in session, verified against the returned ID token
    nonce = secrets.token_urlsafe(16)
    session['oauth_nonce'] = nonce
    redirect_uri = url_for('google_callback', _external=True)
    return google.authorize_redirect(redirect_uri, nonce=nonce)


@app.route('/auth/google/callback')
def google_callback():
    """Handle the redirect back from Google"""
    if not GOOGLE_OAUTH_ENABLED:
        flash('Google sign-in isn\'t configured.', 'error')
        return redirect(url_for('login'))

    try:
        token = google.authorize_access_token()
        nonce = session.pop('oauth_nonce', None)
        userinfo = google.parse_id_token(token, nonce=nonce) if nonce else None
        if not userinfo:
            userinfo = token.get('userinfo')
    except Exception as e:
        print(f"Google OAuth error: {e}")
        flash('Google sign-in failed. Please try again or use email/password.', 'error')
        return redirect(url_for('login'))

    if not userinfo or not userinfo.get('email'):
        flash('Could not retrieve your Google account details. Please try again.', 'error')
        return redirect(url_for('login'))

    google_id = userinfo['sub']
    email = userinfo['email']
    name = userinfo.get('name') or email.split('@')[0]
    avatar_url = userinfo.get('picture')

    # Look up by google_id first, then by email (account linking)
    user = User.query.filter_by(google_id=google_id).first()

    if not user:
        user = User.query.filter_by(email=email).first()
        if user:
            # Existing local account with this email — link Google to it
            user.google_id = google_id
            user.avatar_url = user.avatar_url or avatar_url
        else:
            # Brand new user via Google
            user = User(
                username=_unique_username(name),
                email=email,
                google_id=google_id,
                avatar_url=avatar_url,
                auth_provider='google',
            )
            db.session.add(user)

    try:
        db.session.commit()
    except Exception as e:
        db.session.rollback()
        print(f"Google account save error: {e}")
        flash('An error occurred while signing you in with Google. Please try again.', 'error')
        return redirect(url_for('login'))

    login_user(user)
    flash(f'✅ Welcome, {user.username}!', 'success')
    return redirect(url_for('dashboard'))


@app.route('/dashboard')
@login_required
def dashboard():
    """Protected dashboard"""
    return render_template('dashboard.html')


@app.route('/logout')
@login_required
def logout():
    """User logout"""
    logout_user()
    flash('✅ You have been logged out successfully.', 'info')
    return redirect(url_for('home'))


# ==================== Error Handlers ====================
@app.errorhandler(404)
def not_found(error):
    """Handle 404 errors"""
    return render_template('error.html', error_code=404, error_msg='Page not found'), 404


@app.errorhandler(500)
def server_error(error):
    """Handle 500 errors"""
    db.session.rollback()
    print(f"Server error: {error}")
    return render_template('error.html', error_code=500, error_msg='Server error'), 500


# ==================== CLI Commands ====================
@app.cli.command()
def init_db():
    """Initialize the database"""
    with app.app_context():
        try:
            db.create_all()
            print('✅ Database initialized successfully!')
        except Exception as e:
            print(f'❌ Error initializing database: {e}')


@app.cli.command()
def reset_db():
    """Reset the database"""
    with app.app_context():
        try:
            db.drop_all()
            db.create_all()
            print('✅ Database reset successfully!')
        except Exception as e:
            print(f'❌ Error resetting database: {e}')


# ==================== Application Entry ====================
if __name__ == '__main__':
    with app.app_context():
        try:
            db.create_all()
            print('✅ Database ready')
        except Exception as e:
            print(f'❌ Database error: {e}')
            sys.exit(1)

    port = int(os.getenv('PORT', 5000))
    debug = os.getenv('FLASK_ENV', 'development') == 'development'

    print(f"\n🚀 Starting PRODIGY_FD_01")
    print(f"📍 Running on: http://127.0.0.1:{port}")
    print(f"🔧 Debug mode: {debug}")
    print(f"🔑 Google OAuth: {'enabled' if GOOGLE_OAUTH_ENABLED else 'disabled (see .env.example)'}\n")

    app.run(debug=debug, host='127.0.0.1', port=port)
