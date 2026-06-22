from database import get_connection


class Invoice:

    @staticmethod
    def create_invoice(customer_id, amount):

        conn = get_connection()
        cursor = conn.cursor()

        cursor.execute(
            """
            INSERT INTO invoices
            (customer_id, amount, status)
            VALUES (?, ?, ?)
            """,
            (customer_id, amount, "Pending")
        )

        conn.commit()
        conn.close()

    @staticmethod
    def get_all_invoices():

        conn = get_connection()
        cursor = conn.cursor()

        cursor.execute(
            """
            SELECT *
            FROM invoices
            """
        )

        invoices = cursor.fetchall()

        conn.close()

        return invoices