import os
import streamlit as st
from dotenv import load_dotenv

load_dotenv()

try:
    mysql_secrets = st.secrets["mysql"]
except (KeyError, FileNotFoundError):
    mysql_secrets = None
except Exception as e:
    if type(e).__name__ == "StreamlitSecretNotFoundError":
        mysql_secrets = None
    else:
        raise

if mysql_secrets:
    DB_HOST = mysql_secrets["host"]
    DB_PORT = int(mysql_secrets["port"])
    DB_USER = mysql_secrets["user"]
    DB_PASSWORD = mysql_secrets["password"]
    DB_NAME = mysql_secrets["database"]
else:
    DB_HOST = os.getenv("DB_HOST", "localhost")
    DB_PORT = int(os.getenv("DB_PORT", "3306"))
    DB_USER = os.getenv("DB_USER", "root")
    DB_PASSWORD = os.getenv("DB_PASSWORD", "")
    DB_NAME = os.getenv("DB_NAME", "payflow_db")