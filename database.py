
import pymysql
import pandas as pd


def get_connection():

    connection = pymysql.connect(
        host="localhost",
        user="root",
        password="",
        database="hospital_eds",
        port=3306,
        charset="utf8mb4"
    )

    return connection


def read_data(query):

    connection = get_connection()

    try:
        df = pd.read_sql(query, connection)
        return df

    finally:
        connection.close()


def get_total(table_name):

    allowed_tables = [
        "patients",
        "admissions",
        "treatments",
        "billing",
        "appointments",
        "providers",
        "hospitals"
    ]

    if table_name not in allowed_tables:
        raise ValueError("Nama tabel tidak valid")

    connection = get_connection()

    try:
        with connection.cursor() as cursor:
            cursor.execute(
                f"SELECT COUNT(*) FROM `{table_name}`"
            )
            result = cursor.fetchone()

        return result[0]

    finally:
        connection.close()
