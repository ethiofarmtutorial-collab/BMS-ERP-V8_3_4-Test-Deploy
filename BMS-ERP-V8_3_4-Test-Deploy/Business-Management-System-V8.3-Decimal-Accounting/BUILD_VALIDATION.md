# Build validation

- Python source syntax: passed (`py_compile` for app.py, create_super_admin.py, make_env.py, db_layer.py, accounting.py).
- Password policy: supplied test password meets the configured Super Admin complexity rules (18 characters; lower/upper/digit/symbol).
- ZIP contents: includes bilingual login/recovery templates, password visibility controls, Twilio Verify integration, environment example, and deployment instructions.
- Automated pytest suite: not executed in the build environment because Flask is not installed (`ModuleNotFoundError: flask`). Install `requirements.txt` and run `pytest -q` before production deployment.
- Live SMS: not tested; requires valid Twilio Verify credentials and a reachable phone number.
- Live deployment: not tested; configure persistent PostgreSQL and host environment variables before deploying.
