from database import connect

class Customer:

    @staticmethod
    def add_customer(name, email):

        conn = connect()
        cur = conn.cursor()

        cur.execute(
            "INSERT INTO customers(name,email) VALUES(?,?)",
            (name, email)
        )

        conn.commit()
        conn.close()

        print("Customer Added Successfully")

    @staticmethod
    def view_customers():

        conn = connect()
        cur = conn.cursor()

        cur.execute("SELECT * FROM customers")

        rows = cur.fetchall()

        conn.close()

        for row in rows:
            print(row)