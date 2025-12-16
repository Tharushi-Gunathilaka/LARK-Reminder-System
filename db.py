import pymysql
import os
from dotenv import load_dotenv

load_dotenv()

# Force load .env from current directory
load_dotenv(dotenv_path=os.path.join(os.getcwd(), ".env"))

def get_connection():
    print("DB_USER =", os.getenv("DB_USER"))
    print("DB_PASSWORD =", "SET" if os.getenv("DB_PASSWORD") else "NOT SET")

    return pymysql.connect(
        host=os.getenv("DB_HOST"),
        user=os.getenv("DB_USER"),
        password=os.getenv("DB_PASSWORD"),
        database=os.getenv("DB_NAME"),
        cursorclass=pymysql.cursors.DictCursor
    )