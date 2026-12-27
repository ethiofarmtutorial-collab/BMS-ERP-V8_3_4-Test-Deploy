"""Generate a ready .env with strong random secrets:  python make_env.py"""
import secrets, os
if os.path.exists(".env"):
    raise SystemExit(".env already exists - not overwritten.")
open(".env", "w").write(
    f"POSTGRES_PASSWORD={secrets.token_urlsafe(24)}\n"
    f"SECRET_KEY={secrets.token_hex(32)}\n"
    "DOMAIN=\n"
    "ADMIN_EMAIL=nebamom609@gmail.com\n"
    "ADMIN_PASSWORD=ABCDEFfdase@20076A\n"
    "APP_ENV=production\nHTTPS=1\nTRUST_PROXY=1\n"
    "TWILIO_ACCOUNT_SID=\nTWILIO_AUTH_TOKEN=\nTWILIO_VERIFY_SERVICE_SID=\n"
)
print(".env created. Review the test Super Admin credentials, set a database URL and configure SMS credentials if required.")
