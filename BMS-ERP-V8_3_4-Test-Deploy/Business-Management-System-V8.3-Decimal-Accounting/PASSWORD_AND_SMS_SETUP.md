# Login, bilingual UI, and SMS password recovery

## Local setup
1. Copy `.env.example` to `.env` and set a unique `SECRET_KEY` and a working `DATABASE_URL` (or configure `SQLITE_PATH` for local-only testing).
2. Install dependencies: `pip install -r requirements.txt`.
3. Set the environment variables from `.env` in your shell/hosting dashboard. The included test Super Admin email/password are for initial testing only. The startup script creates the Super Admin only if the account does not already exist; it does not reset the password on restarts.
4. Start with `sh start.sh` (Linux/macOS) or `python create_super_admin.py` followed by `waitress-serve --listen=0.0.0.0:8000 app:app` on Windows.
5. After the first successful Super Admin login, remove `ADMIN_PASSWORD` from the host environment and change the password from the Password page.

## SMS password recovery
The app uses Twilio Verify SMS. Create a Twilio Verify Service and configure these environment variables in the hosting dashboard:
- `TWILIO_ACCOUNT_SID`
- `TWILIO_AUTH_TOKEN`
- `TWILIO_VERIFY_SERVICE_SID`

Each user must have a verified, reachable mobile number saved in their account. The registration form now requests a phone number. Existing accounts need their phone number added to the users table by an administrator or through a future profile-management screen. Use international E.164 format, for example `+2519XXXXXXXX`.

The forgot-password flow sends a one-time code through Twilio Verify. The provider validates the code and the user can then set a new password. Without valid SMS provider credentials, SMS delivery is disabled; the app does not display or silently bypass OTP codes.

## Language and password visibility
The login and recovery screens show Amharic and English together. The header provides Amharic/English preference controls. Password fields include Show/Hide controls.

## Deployment
For Render, Railway, or another platform, use Python 3.11+ and install `requirements.txt`. Configure the environment variables in the provider dashboard, attach persistent PostgreSQL, and use `sh start.sh` as the start command. For Docker/VPS, use the included Dockerfile and docker-compose files. No ZIP can guarantee deployment on every host: the host must support Python, persistent database storage, environment variables, and outbound HTTPS for SMS.

## Security notes
- The test password is a temporary bootstrap credential, not a production password.
- Do not publish `.env`, database files, Twilio credentials, or the ZIP with active secrets.
- `SECRET_KEY` must be unique and stable for each deployment.
- Back up the existing database before applying the updated application.
