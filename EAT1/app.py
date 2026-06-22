from flask import Flask, render_template, request, redirect
import inspect

from database import initialize_database
from customer import Customer
from invoice import Invoice
from payment import PaymentService

app = Flask(__name__)

initialize_database()


@app.route("/")
def home():

    customers = Customer.get_all_customers()
    invoices = Invoice.get_all_invoices()

    return render_template(
        "index.html",
        customers=customers,
        invoices=invoices
    )


@app.route("/add_customer", methods=["POST"])
def add_customer():

    name = request.form["name"]
    email = request.form["email"]

    Customer.add_customer(name, email)

    return redirect("/")


@app.route("/create_invoice", methods=["POST"])
def create_invoice():

    customer_id = request.form["customer_id"]
    amount = request.form["amount"]

    Invoice.create_invoice(customer_id, amount)

    return redirect("/")


@app.route("/pay/<int:invoice_id>")
def pay(invoice_id):

    PaymentService.process_payment(invoice_id)

    return redirect("/")


@app.route("/module-analysis")
def module_analysis():

    report = []

    expected_class = "PaymentService"
    expected_method = "process_payment"

    import payment

    found_classes = []

    for name, obj in inspect.getmembers(payment):
        if inspect.isclass(obj):
            found_classes.append(name)

    class_found = hasattr(payment, expected_class)

    method_found = False
    actual_methods = []

    if class_found:

        cls = getattr(payment, expected_class)

        actual_methods = [
            name for name, _ in inspect.getmembers(cls)
            if not name.startswith("__")
        ]

        method_found = expected_method in actual_methods

    report.append({
        "item": "Expected Class",
        "expected": expected_class,
        "actual": ", ".join(found_classes),
        "status": "PASS" if class_found else "FAIL"
    })

    report.append({
        "item": "Expected Method",
        "expected": expected_method,
        "actual": ", ".join(actual_methods)
        if actual_methods else "Class Missing",
        "status": "PASS" if method_found else "FAIL"
    })

    overall_status = (
        "NO ISSUES FOUND"
        if class_found and method_found
        else "INTEGRATION FAILURE DETECTED"
    )

    return render_template(
        "module_analysis.html",
        report=report,
        overall_status=overall_status
    )


if __name__ == "__main__":
    app.run(
        host="0.0.0.0",
        port=5000,
        debug=True
    )