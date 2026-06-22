\# Legacy Billing System - Error Analysis Project



\## Overview



This project is a Flask-based Legacy Billing System developed for Software Engineering Error Analysis.



The system allows:



\- Customer Management

\- Invoice Generation

\- Payment Processing

\- Module Analysis

\- Error Demonstration

\- Refactoring Impact Analysis



The project demonstrates how improper refactoring by different developers can introduce inconsistencies between modules and lead to integration failures.



\---



\## Technologies Used



\- Python 3

\- Flask

\- SQLite

\- Docker

\- Git



\---



\## Project Structure



```text

billing-system/

│

├── app.py

├── database.py

├── customer.py

├── invoice.py

├── payment.py

│

├── templates/

│   ├── index.html

│   └── module\_analysis.html

│

├── static/

│   └── style.css

│

├── requirements.txt

├── Dockerfile

├── README.md

└── billing.db

```



\---



\## Features



\### Customer Module



\- Add Customers

\- View Customer Details



\### Invoice Module



\- Create Invoices

\- View Invoices



\### Payment Module



\- Process Payments

\- Update Invoice Status



\### Module Analysis



\- Detect Missing Classes

\- Detect Missing Methods

\- Identify Integration Failures



\---



\## Installation



\### Clone Repository



```bash

git clone <repository-url>

cd billing-system

```



\### Install Dependencies



```bash

pip install -r requirements.txt

```



\### Run Application



```bash

python app.py

```



Open:



```text

http://localhost:5000

```



\---



\## Docker Execution



\### Build Docker Image



```bash

docker build -t billing-system .

```



\### Run Docker Container



```bash

docker run -p 5000:5000 billing-system

```



Open:



```text

http://localhost:5000

```



\---



\## Error Analysis Scenario



\### Original Module



```python

class PaymentService:



&#x20;   @staticmethod

&#x20;   def process\_payment(invoice\_id):

&#x20;       pass

```



\### Refactored Module



```python

class PaymentManager:



&#x20;   @staticmethod

&#x20;   def ProcessPayment(invoice\_id):

&#x20;       pass

```



\---



\## Error Introduced



Developer A partially refactored the payment module:



\- PaymentService → PaymentManager

\- process\_payment() → ProcessPayment()



Developer B continued using the old implementation.



The application still expected:



```python

from payment import PaymentService

```



This resulted in module inconsistency and integration failure.



\---



\## Error Identification



\### Problems



\- Inconsistent class naming

\- Inconsistent method naming

\- Broken module dependencies

\- Integration failure



\### Runtime Error



```text

ImportError:

cannot import name 'PaymentService'

```



or



```text

AttributeError:

type object has no attribute 'process\_payment'

```



\---



\## Root Cause Analysis



The refactoring process was performed by different developers without following coding standards.



Changes made in one module were not propagated to dependent modules.



No integration testing was performed after refactoring.



\---



\## Impact



\- Payment processing unavailable

\- Billing workflow interrupted

\- Increased maintenance effort

\- Reduced reliability



\---



\## Correction



Standardize module naming conventions:



```python

class PaymentService:



&#x20;   @staticmethod

&#x20;   def process\_payment(invoice\_id):

&#x20;       pass

```



Update all imports and method calls.



Perform integration testing before deployment.



\---



\## Expected Result After Fix



\- Successful payment processing

\- Consistent module structure

\- Improved maintainability

\- Successful integration



\---



\## Learning Outcome



This project demonstrates the importance of:



\- Coding Standards

\- Refactoring Practices

\- Integration Testing

\- Software Maintainability

\- Change Management

\- System Evolution

