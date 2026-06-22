from database import connect

class Payment:

    @staticmethod
    def process_payment(invoice_id):

        conn = connect()
        cur = conn.cursor()

        cur.execute("""
        UPDATE invoices
        SET status='Paid'
        WHERE id=?
        """, (invoice_id,))

        conn.commit()
        conn.close()

        print("Payment Successful")