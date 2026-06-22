from database import get_connection


class Customer:

    @staticmethod
    def add_customer(name, email):

        conn = get_connection()
        cursor = conn.cursor()

        cursor.execute(
            """
            INSERT INTO customers(name,email)
            VALUES(?,?)
            """,
            (name, email)
        )

        conn.commit()
        conn.close()

    @staticmethod
    def get_all_customers():

        conn = get_connection()
        cursor = conn.cursor()

        cursor.execute(
            "SELECT * FROM customers"
        )

        customers = cursor.fetchall()

        conn.close()

        return customers