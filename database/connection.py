import os
import mysql.connector
from config import DB_HOST, DB_PORT, DB_USER, DB_PASSWORD, DB_NAME

def get_connection():
    connection_options = {
        "host": DB_HOST,
        "port": DB_PORT,
        "user": DB_USER,
        "password": DB_PASSWORD,
        "database": DB_NAME,
        "autocommit": False
    }

    # Enable SSL certificate verification for Aiven
    if DB_HOST != "localhost" and DB_HOST != "127.0.0.1":
        ca_path = os.path.join(os.path.dirname(__file__), "ca.pem")
        connection_options.update({
            "ssl_ca": ca_path,
            "ssl_verify_cert": True,
            "ssl_verify_identity": True
        })

    return mysql.connector.connect(**connection_options)