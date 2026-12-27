"""Create (or reset) the platform Super Admin. No credentials are stored in this file.

Interactive (asks for email + hidden password):
    python create_super_admin.py
Automatic first-run (used by start.sh when ADMIN_EMAIL + ADMIN_PASSWORD are set
as host environment variables): creates the account only if it does not exist,
and never changes an existing password on later restarts.
Explicit reset of an existing Super Admin password:
    python create_super_admin.py --reset
"""
import getpass
import os
import sys

from werkzeug.security import generate_password_hash

from db_layer import IntegrityError
from app import db, admin_password_problem

ADMIN_NAME = "Super Admin"


def main():
    reset = "--reset" in sys.argv
    email = os.environ.get("ADMIN_EMAIL", "").strip().lower()
    password = os.environ.get("ADMIN_PASSWORD", "")
    pw_hash = os.environ.get("ADMIN_PASSWORD_HASH", "").strip()
    env_mode = bool(email and (password or pw_hash))

    if not email:
        email = input("Super Admin email: ").strip().lower()
    if not email or "@" not in email:
        raise SystemExit("A valid email is required.")

    if not pw_hash:
        if not password:
            password = getpass.getpass("Super Admin password (hidden): ")
            if password != getpass.getpass("Repeat password: "):
                raise SystemExit("Passwords do not match.")
        problem = admin_password_problem(password)
        if problem:
            raise SystemExit(problem)
        pw_hash = generate_password_hash(password)
    del password

    try:
        with db() as conn:
            existing = conn.execute("SELECT id, role FROM users WHERE lower(email)=?", (email,)).fetchone()
            if existing:
                if existing["role"] != "super_admin":
                    raise SystemExit("Stopped: this email belongs to a non-Super Admin account. Nothing changed.")
                if env_mode and not reset:
                    print("Super Admin already exists; password left unchanged.")
                    return
                conn.execute("UPDATE users SET password=?, must_change=0 WHERE id=?", (pw_hash, existing["id"]))
                print("Super Admin password was reset.")
                return
            conn.execute(
                "INSERT INTO users(name,email,password,business,role,owner_id,organization_id) "
                "VALUES(?,?,?,'Platform','super_admin',NULL,NULL)",
                (ADMIN_NAME, email, pw_hash),
            )
    except IntegrityError:
        raise SystemExit("Stopped: this email is already registered.")
    print("Super Admin created:", email)
    print("Sign in at /login. Remove ADMIN_PASSWORD from the host environment afterwards.")


if __name__ == "__main__":
    main()
