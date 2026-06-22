from database import get_connection


class PaymentService:

    @staticmethod
    def process_payment(invoice_id):

        conn = get_connection()
        cursor = conn.cursor()

        cursor.execute(
            """
            UPDATE invoices
            SET status='Paid'
            WHERE id=?
            """,
            (invoice_id,)
        )

        conn.commit()
        conn.close()

        return True