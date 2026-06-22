from database import connect

class Invoice:

    @staticmethod
    def generate_invoice(customer_id, amount):

        conn = connect()
        cur = conn.cursor()

        cur.execute("""
        INSERT INTO invoices(customer_id,amount,status)
        VALUES(?,?,?)
        """, (customer_id, amount, "Pending"))

        conn.commit()
        conn.close()

        print("Invoice Generated")

    @staticmethod
    def view_invoices():

        conn = connect()
        cur = conn.cursor()

        cur.execute("SELECT * FROM invoices")

        rows = cur.fetchall()

        conn.close()

        for row in rows:
            print(row)