# Setting up "Continue with Google"

This app uses Google OAuth 2.0 to let people sign in with their Google account. To turn it on, you need a **Client ID** and **Client Secret** from Google Cloud — both free, no billing required for this use case.

If `GOOGLE_CLIENT_ID` / `GOOGLE_CLIENT_SECRET` are left blank in `.env`, the app still runs fine — the "Continue with Google" button just shows a message telling the visitor it isn't set up yet, instead of crashing.

## 1. Create a Google Cloud project

1. Go to [console.cloud.google.com](https://console.cloud.google.com/) and sign in.
2. Click the project dropdown (top left) → **New Project**.
3. Name it something like `prodigy-auth` → **Create**.
4. Make sure the new project is selected in the dropdown before continuing.

## 2. Configure the OAuth consent screen

1. In the left sidebar: **APIs & Services → OAuth consent screen**.
2. Choose **External** (unless you have a Google Workspace org) → **Create**.
3. Fill in the required fields:
   - App name: `prodigy_auth`
   - User support email: your email
   - Developer contact email: your email
4. Click through **Save and Continue** on the Scopes and Test users screens — defaults are fine for development. The default scopes (`openid`, `email`, `profile`) already cover what this app needs.
5. On the summary screen, click **Back to Dashboard**.

> While the app is in "Testing" mode, only the Google accounts you explicitly add as test users can sign in. Add your own Google account under **Audience → Test users** so you can try it yourself.

## 3. Create the OAuth Client ID

1. Left sidebar: **APIs & Services → Credentials**.
2. **Create Credentials → OAuth client ID**.
3. Application type: **Web application**.
4. Name: `prodigy_auth web client`.
5. Under **Authorized redirect URIs**, click **Add URI** and add:
   ```
   http://127.0.0.1:5000/auth/google/callback
   ```
   If you also test on `localhost` instead of `127.0.0.1`, add that variant too:
   ```
   http://localhost:5000/auth/google/callback
   ```
6. Click **Create**. A popup shows your **Client ID** and **Client Secret** — copy both now (you can always view the Client ID again later, but treat the secret like a password).

## 4. Add the credentials to your project

In your project folder, open `.env` (copy from `.env.example` first if you haven't already):

```bash
cp .env.example .env
```

Then fill in:

```env
GOOGLE_CLIENT_ID=your-client-id.apps.googleusercontent.com
GOOGLE_CLIENT_SECRET=your-client-secret
```

Save the file and restart the app:

```bash
python app.py
```

You should see `🔑 Google OAuth: enabled` in the startup log. The "Continue with Google" button on the login and register pages will now work.

## How it works in this app

- First-time Google sign-in creates a new account automatically — no separate "register with Google" step needed.
- If a Google email matches an existing email/password account, the accounts are linked automatically (Google becomes an additional way to sign into the same account).
- Google-only accounts have no password set, so the email/password login form correctly rejects a password attempt and points the person to the Google button instead.
- The dashboard shows which method (`Email & password` or `Google`) was used to sign in.

## Going to production

Before deploying anywhere public:

- Move the consent screen out of **Testing** into **In production** (Google will ask for a privacy policy URL and may require verification depending on scopes — the default scopes used here are low-risk).
- Add your real deployed domain's callback URL, e.g. `https://yourapp.com/auth/google/callback`, under **Authorized redirect URIs** — `127.0.0.1` won't work once it's live.
- Set `SECRET_KEY` to a long random value (not the default placeholder) and keep `.env` out of version control — it already is, via `.gitignore`.

## Troubleshooting

| Symptom | Likely cause |
|---|---|
| Button shows "Google sign-in isn't configured yet" | `.env` is missing the credentials, or the app wasn't restarted after editing `.env` |
| `redirect_uri_mismatch` error from Google | The URI in **Authorized redirect URIs** doesn't exactly match what the app sends (check `http` vs `https`, trailing slashes, `127.0.0.1` vs `localhost`) |
| `Error 403: access_denied` from Google | Your Google account isn't added as a test user yet, and the app is still in Testing mode |
