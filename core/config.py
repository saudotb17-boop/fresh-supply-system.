import os
DATABASE_URL = os.getenv("DATABASE_URL", "sqlite:///./freshsupply.db")
APP_SECRET = os.getenv("APP_SECRET", "change-this-secret-for-production")
