import os
import psycopg
from models import LoanRecord
from dotenv import load_dotenv

# Load variables from .env
load_dotenv()

def get_db_connection():
    """Establish and return a PostgreSQL database connection."""

    connection = psycopg.connect(
        host=os.getenv("DB_HOST"),
        port=os.getenv("DB_PORT"),
        dbname=os.getenv("DB_NAME"),
        user=os.getenv("DB_USER"),
        password=os.getenv("DB_PASSWORD")
    )

    return connection


def read_loan_records_from_db() -> list[LoanRecord]:
    """Fetch loan records from PostgreSQL."""

    records = []

    connection = get_db_connection()

    try:
        with connection.cursor() as cursor:
            cursor.execute("""
                SELECT
                    loan_id,
                    customer_name,
                    loan_amount_inr,
                    status,
                    issue_date
                FROM loans
                ORDER BY loan_id;
            """)

            rows = cursor.fetchall()

            for row in rows:
                loan = LoanRecord(
                    loan_id=row[0],
                    customer_name=row[1],
                    loan_amount_inr=row[2],
                    status=row[3],
                    issue_date=row[4]
                )

                records.append(loan)

    finally:
        connection.close()

    return records
