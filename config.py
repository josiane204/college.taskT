import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

DB_BACKEND = "sqlite"

SQLITE_PATH = os.path.join(BASE_DIR, "student_portal.db")

SQLSERVER_CONN = (
    "DRIVER={ODBC Driver 17 for SQL Server};"
    "SERVER=localhost;DATABASE=StudentPortal;Trusted_Connection=yes;"
)