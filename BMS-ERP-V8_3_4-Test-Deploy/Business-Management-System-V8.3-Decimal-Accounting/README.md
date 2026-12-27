# Business Management System V8.3 — Multi-Tenant SaaS + Decimal Accounting

Flask application for multiple independent organizations on one hosted website. Public self-registration is disabled by default; the platform Super Admin can create organizations. The free plan has no payment gateway or paid subscription requirement.

## Architecture

- Flask application, Jinja templates and existing business modules.
- PostgreSQL for hosted production deployments; SQLite remains available for local development.
- Every organization has a stable `organization_id`. Business tables store both `organization_id` and the owning account's `user_id`.
- Business queries are scoped by both the owner account and organization ID. Product-to-transaction foreign keys in PostgreSQL also enforce that referenced products belong to the same organization.
- PostgreSQL connection pooling is enabled (default maximum 20; configure with `DB_POOL_MAX`).
- Gunicorn is used in the Linux container; Waitress remains available for Windows/local use.

## Local development with SQLite

1. Install Python 3.10+.
2. Create and activate a virtual environment.
3. Install dependencies: `python -m pip install -r requirements.txt`.
4. Run: `python app.py`.
5. Open `http://127.0.0.1:5000`.

SQLite database path defaults to `business.db`. Set `SQLITE_PATH` to use a different file.

## Production deployment with Docker Compose and PostgreSQL

1. Install Docker Engine and the Docker Compose plugin on your Linux server.
2. Copy `.env.example` to `.env`.
3. Set `POSTGRES_PASSWORD` to a long random value (hex characters are easiest for URL-safe connection strings).
4. Set `SECRET_KEY` to a separate cryptographically random value (at least 32 random bytes, encoded as hex).
5. Start the stack: `docker compose up -d --build`.
6. Check `http://SERVER_HOST:8000/healthz` (put the app behind HTTPS reverse proxy before public use).
7. Create the first platform admin inside the web container: `docker compose exec web python create_super_admin.py`. Run the same command again to reset the password for an existing Super Admin email.
8. Sign in at `/login`; the Super Admin can create organizations and users. Public self-registration is also enabled.

The compose file persists PostgreSQL data in a named Docker volume. It does not configure a public domain, TLS certificates, firewall, cloud backups or monitoring; configure those at the hosting provider/reverse proxy layer. Do not expose PostgreSQL port 5432 to the public internet. Run `DATABASE_URL=... ./backup_postgres.sh` on a schedule, copy the resulting dump to encrypted off-site storage, and test restore procedures regularly. Public self-registration is disabled by default; the platform Super Admin creates company accounts. Only enable `ALLOW_REGISTRATION=1` temporarily for controlled testing.

## Migrate existing V6 SQLite data to PostgreSQL

**Take a backup first and test on a copy.** Do not run a migration against the only copy of production data.

1. Stop the old app and copy `business.db` to a safe location.
2. Start the PostgreSQL service and set `DATABASE_URL` to the target database connection string in the environment where the migration command will run.
3. Set `SQLITE_PATH` to the copied SQLite database path.
4. Install requirements in that environment.
5. Run `python migrate_sqlite_to_postgres.py` once against a new/empty PostgreSQL database.
6. Compare row counts for organizations, users, products, sales, purchases, expenses, samples and losses. Test login and confirm that two different organizations cannot see each other's records.
7. Only then point the production web service at the PostgreSQL `DATABASE_URL`.

The migration preserves primary IDs and resets PostgreSQL sequences. It is intended for the V6 SQLite schema. For older V5 databases, upgrade and verify them with the V6 SQLite application first, then migrate the resulting database.

## Super Admin privacy boundary

The Super Admin never keeps a working owner password: accounts created or reset by the Super Admin must set a new password at first sign-in (`must_change`), every create/reset/suspend is written to `admin_audit`, and the owner sees a warning on the dashboard after a platform reset. The Super Admin still can reset an owner's password; this is visible but not impossible, so combine it with MFA and database access controls.


The platform Super Admin can create, activate, suspend and administer organization accounts. The Super Admin is explicitly denied access to tenant business-data routes and cannot view company sales, purchases, inventory, customers, expenses, profit or reports. The dashboard shows only organization-account metadata needed for account administration. Company owners and staff access only their own organization's business data.

## Super Admin

No credentials are stored in the code. Set `ADMIN_EMAIL` and `ADMIN_PASSWORD` as host environment variables and `start.sh` creates the first Super Admin on first start (existing accounts are never changed on restart). Or run `python create_super_admin.py` for a hidden-password prompt; add `--reset` to reset an existing Super Admin. Remove `ADMIN_PASSWORD` from the environment after first login. See [DEPLOY.md](DEPLOY.md).

## Operational and security requirements before public launch

This is a PostgreSQL-ready application foundation, not a completed independent security certification. Before real production use:

- Put it behind HTTPS and set `HTTPS=1`; production mode refuses to start without `SECRET_KEY`.
- Use a dedicated PostgreSQL database role with only required privileges; keep credentials outside source control. For managed PostgreSQL, set `PGSSLMODE=require` (the production default); the included same-host Docker Compose network explicitly uses `PGSSLMODE=disable`.
- Restrict network access to PostgreSQL and use managed secrets.
- Configure scheduled encrypted off-site backups and test restoration regularly.
- Add centralized logging, error monitoring, uptime alerts and an incident-response process.
- Login throttling is stored in the configured database and shared across app workers; set `TRUST_PROXY=1` only behind a trusted reverse proxy.
- Add MFA for platform administrators and account recovery; review audit-log coverage and employee activation/deactivation workflows.
- Run automated tests against both SQLite and PostgreSQL, plus a tenant-isolation security test suite, before public launch.
- Review financial workflows and use a decimal-safe money type/accounting ledger before relying on the system for statutory accounts.

There is no hard-coded 30-organization limit. Actual capacity depends on the server, PostgreSQL sizing, worker count, query performance and backup/monitoring setup.


## Other hosting providers

See [HOSTING.md](HOSTING.md) for provider-neutral deployment settings, persistent database requirements, and Super Admin creation/password reset instructions.


## V8 changes
- Purchases now use a **weighted-average cost**, so old stock is no longer re-valued at the latest price.
- **Later payments** on credit sales (customer debt) and credit purchases (supplier debt); dashboard shows supplier debt.
- Owner can delete eligible wrong sales, expenses, samples and losses (stock is restored) and correct a product's buy price and stock. Purchase deletion is intentionally disabled because historical weighted-average stock cost cannot yet be safely reversed.
- Every record stores **who entered it** (`created_by`); shown on sales and purchases.
- Dates are validated; money is rounded to 2 decimals; lists are paged (100 per page).
- Security headers (CSP, X-Frame-Options, HSTS when HTTPS=1); `TRUST_PROXY=1` for reverse proxies; non-root Docker user; PostgreSQL start-up lock for multiple workers; `backup.py` honours `SQLITE_PATH`.
- Exact currency calculations use Python `Decimal` and dedicated exact database columns; legacy floating-point columns remain for compatibility. Login throttling is persisted in the configured database. Purchase deletion remains disabled until a complete stock-cost ledger is available.


### Super Admin privacy
The Super Admin organization table shows Account ID, organization name, owner
email, status, and creation date only. It does not show owner names, staff/user
counts, or company transaction data. Business-data routes remain inaccessible
to the platform Super Admin.

### Login throttling and purchase history
Login throttling is persisted in the configured database and shared by app
workers. Configure `TRUST_PROXY=1` only behind a trusted reverse proxy. Purchase
record deletion is intentionally disabled until a complete stock-cost ledger
can safely reverse historical weighted-average calculations.


### Remaining production hardening
This build does not yet implement TOTP/MFA and has not undergone an independent
security or accounting audit. Exact currency values are stored in dedicated
Decimal-safe columns (SQLite text representation; PostgreSQL NUMERIC), while
legacy floating-point columns remain for compatibility. Back up the database,
verify the additive migration and balances on a copy of the real database, add
MFA for platform administrators, and run the full test suite against both
SQLite and PostgreSQL before production use.

## Decimal Accounting

V8.3 uses Python `Decimal` and dedicated exact database columns for currency values. See [DECIMAL_ACCOUNTING.md](DECIMAL_ACCOUNTING.md) for the precision policy, migration behavior, backup recommendation, and tests. The database migration is additive and retains the legacy numeric columns for compatibility.

## Universal industry profile

V8.3.4 adds an organization-level industry profile selected during Super Admin organization creation. Supported profiles include retail/trading, wholesale, manufacturing, services, construction, hospitality, healthcare, education, agriculture, transport/logistics, NGO/non-profit and general business. See [INDUSTRY_SUPPORT.md](INDUSTRY_SUPPORT.md) for the current feature boundary and sector-specific modules still required. The sector selector is a classification/profile field; it does not imply that every sector workflow is already implemented.

Deployment guide in Amharic: [DEPLOY_AMHARIC.md](DEPLOY_AMHARIC.md). Current package validation limitations: [BUILD_VALIDATION.md](BUILD_VALIDATION.md).

## Bilingual login, show/hide password, and SMS recovery

The login and password recovery pages provide Amharic + English labels and password Show/Hide controls. Users can select Amharic or English in the header. Registration collects a mobile number when self-registration is enabled.

Password recovery is implemented with Twilio Verify SMS. Configure `TWILIO_ACCOUNT_SID`, `TWILIO_AUTH_TOKEN`, and `TWILIO_VERIFY_SERVICE_SID` in the host environment. Users must have a unique mobile number saved in their account; legacy accounts need their phone number added before recovery can work. OTP verification is performed by Twilio, and the reset session expires after ten minutes. SMS recovery cannot work until a real SMS provider account and Verify service are configured.

See `PASSWORD_AND_SMS_SETUP.md` for local setup, Render/other-host deployment, and security notes. The sample Super Admin credentials in `.env.example` are for initial testing only; change them after the first login and never publish an active `.env` file.
