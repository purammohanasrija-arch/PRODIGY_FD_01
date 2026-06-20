# prodigy_auth

A secure authentication system built with Flask — registration, login, hashed passwords, and protected routes, with a live "security console" that shows the encryption process happening in real time instead of just claiming it's secure.

> **PRODIGY InfoTech Web Development Internship — Task 01**

![Status](https://img.shields.io/badge/status-complete-b9ff3f?style=flat-square)
![Python](https://img.shields.io/badge/python-3.7+-informational?style=flat-square)
![Flask](https://img.shields.io/badge/flask-2.3-black?style=flat-square)

---

## Overview

This is a full-stack authentication system: users can register, log in, and reach a protected dashboard that's only accessible with a valid session. The brief was deliberately simple — but rather than ship a generic login form, I built the UI around a single idea: **show the security, don't just promise it.**

Every auth page includes a live log panel that reacts as you type — hashing steps, salt generation, password entropy, session issuance — so the interface itself demonstrates what's protecting the account.

## Screenshots

**Home — live encryption log on page load**
![Home page](docs/screenshots/home.png)

**Register — real-time password strength + entropy analysis**
![Register page](docs/screenshots/register.png)

**Login — split layout with a reactive auth console**
![Login page](docs/screenshots/login.png)

**Dashboard — protected route, only visible when authenticated**
![Dashboard page](docs/screenshots/dashboard.png)

## Features

- **Secure registration & login** — email/password auth with server-side validation
- **Continue with Google** — OAuth 2.0 sign-in via Authlib, with automatic account creation and account linking by email
- **PBKDF2-SHA256 password hashing** — passwords are never stored in plaintext
- **Session-based auth** via Flask-Login, with protected routes that re-verify on every request
- **Live password strength meter** — calculates character classes and an entropy estimate (bits) as you type, not just a generic weak/strong label
- **Interactive security console** — a signature UI element on the home, login, and register pages that mirrors what the backend is actually doing
- **Fully responsive** — tested down to a 390px mobile viewport
- **Accessible** — visible focus states, semantic form labels, `prefers-reduced-motion` support
- **Custom error pages** for 404 and 500

## Tech stack

| Layer | Tech |
|---|---|
| Backend | Flask, Flask-SQLAlchemy, Flask-Login |
| Auth | Werkzeug password hashing (PBKDF2-SHA256), Authlib (Google OAuth 2.0) |
| Database | SQLite (swappable for PostgreSQL/MySQL via `DATABASE_URL`) |
| Frontend | Jinja2 templates, vanilla CSS (no framework), vanilla JS |
| Fonts | JetBrains Mono, Inter |

No frontend build step — no npm, no bundler. Open the templates and CSS directly and they just work.

## Quick start

```bash
# 1. Clone and enter the project
git clone https://github.com/<your-username>/prodigy_auth.git
cd prodigy_auth

# 2. Install dependencies
pip install -r requirements.txt

# 3. Set up environment
cp .env.example .env

# 4. (Optional) Enable "Continue with Google" — see GOOGLE_OAUTH_SETUP.md
#    Without this, the app still runs fine; the Google button just
#    shows a setup reminder instead of signing people in.

# 5. Run
python app.py
```

Then open **http://localhost:5000**.

For a more detailed walkthrough (virtual environments, Windows-specific steps, troubleshooting), see [`RUN_GUIDE.md`](RUN_GUIDE.md) and [`WINDOWS_SETUP.md`](WINDOWS_SETUP.md). For Google sign-in setup, see [`GOOGLE_OAUTH_SETUP.md`](GOOGLE_OAUTH_SETUP.md).

## Project structure

```
prodigy_auth/
├── app.py                  # Flask app, routes, models
├── requirements.txt
├── .env.example
├── GOOGLE_OAUTH_SETUP.md   # Step-by-step Google Cloud credential setup
├── static/
│   └── style.css           # Design system (single CSS file, CSS custom properties)
├── templates/
│   ├── base.html           # Shared layout, nav, flash messages
│   ├── home.html           # Landing page + live encryption console
│   ├── login.html          # Sign-in form + reactive auth console
│   ├── register.html       # Sign-up form + password strength/entropy console
│   ├── dashboard.html      # Protected route
│   └── error.html          # 404 / 500
└── docs/screenshots/
```

## Design notes

The interface uses a near-black background with a single accent color (`#b9ff3f`) reserved for "verified/secure" states, so it reads clearly against the more common red/green pairing used for errors. Monospace type is used for anything technical (logs, labels, metrics) and a sans-serif for everything conversational, to keep the security console legible without it feeling like a gimmick.

## License

Built for educational purposes as part of the PRODIGY InfoTech internship program.
