import os

# The application settings are created at import time; provide harmless test-only values.
os.environ.setdefault("DB_PASSWORD", "test-password")
os.environ.setdefault("DB_NAME", "test_guestbook")
os.environ.setdefault("DB_USER", "test_user")
