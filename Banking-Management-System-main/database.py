import psycopg2
import os


def get_connection():

    connection = psycopg2.connect(
            host="localhost",
            database="bank_db",
            user="postgres",
            password="jayeed",
            port=5432
    )

    return connection


def create_tables():

    connection = get_connection()
    cursor = connection.cursor()

    try:

        # Customer table
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS customer (

                customer_id SERIAL PRIMARY KEY,
                full_name VARCHAR(100) NOT NULL,
                email VARCHAR(120) UNIQUE NOT NULL,
                phone VARCHAR(20) NOT NULL,
                address TEXT,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP

            )
        """)

        # Account table
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS account (

                account_id SERIAL PRIMARY KEY,

                account_number BIGINT
                    GENERATED ALWAYS AS IDENTITY
                    (START WITH 1000000001)
                    UNIQUE NOT NULL,

                customer_id INTEGER REFERENCES customer(customer_id),

                account_type VARCHAR(20)
                    CHECK (account_type IN ('Savings', 'Current')),

                balance NUMERIC(15,2) DEFAULT 0
                    CHECK (balance >= 0),

                status VARCHAR(10) DEFAULT 'Active'
                    CHECK (status IN ('Active', 'Closed')),

                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP

            )
        """)

        # Transactions table
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS transactions (

                transaction_id BIGSERIAL PRIMARY KEY,

                account_id INTEGER REFERENCES account(account_id),

                transaction_type VARCHAR(20) NOT NULL,

                amount NUMERIC(15,2) NOT NULL
                    CHECK (amount > 0),

                related_account_number BIGINT,

                description TEXT,

                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP

            )
        """)

        connection.commit()

        print("Database tables created successfully!")

    except Exception as e:

        connection.rollback()
        print("Database Error:", e)

    finally:

        cursor.close()
        connection.close()