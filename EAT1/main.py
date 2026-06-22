from database import create_tables
from customer import Customer
from invoice import Invoice
from payment import Payment

create_tables()

while True:

    print("\n===== BILLING SYSTEM =====")
    print("1. Add Customer")
    print("2. View Customers")
    print("3. Generate Invoice")
    print("4. View Invoices")
    print("5. Pay Invoice")
    print("6. Exit")

    choice = input("Enter Choice: ")

    if choice == "1":

        name = input("Name: ")
        email = input("Email: ")

        Customer.add_customer(name, email)

    elif choice == "2":

        Customer.view_customers()

    elif choice == "3":

        cid = int(input("Customer ID: "))
        amount = float(input("Amount: "))

        Invoice.generate_invoice(cid, amount)

    elif choice == "4":

        Invoice.view_invoices()

    elif choice == "5":

        invoice_id = int(input("Invoice ID: "))

        Payment.process_payment(invoice_id)

    elif choice == "6":
        break

    else:
        print("Invalid Choice")