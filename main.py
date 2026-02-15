from datetime import datetime

# -----------------------------
# Product Management
# -----------------------------
class Product:
    def __init__(self, product_id, name, unit_price, quantity):
        self.product_id = product_id
        self.name = name
        self.unit_price = unit_price
        self.quantity = quantity

# -----------------------------
# Customer Management
# -----------------------------
class Customer:
    def __init__(self, customer_id, gender, name, loyalty_points, promotions, contact_no):
        self.customer_id = customer_id
        self.gender = gender
        self.name = name
        self.loyalty_points = loyalty_points
        self.promotions = promotions
        self.contact_no = contact_no

# -----------------------------
# Invoice Management
# -----------------------------
class Invoice:
    def __init__(self, invoice_no, customer, products):
        self.invoice_no = invoice_no
        self.date = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        self.customer = customer
        self.products = products  # List of tuples: (Product, quantity)
        self.total_price = sum(p.unit_price * qty for p, qty in products)

    def display_invoice(self):
        print("\nInvoice No:", self.invoice_no)
        print("Date:", self.date)
        print("Customer:", self.customer.name)
        print("\nPurchased Products:")
        for product, qty in self.products:
            print(f"{product.name} x {qty} = {product.unit_price * qty}")
        print("Total Price:", self.total_price)

# -----------------------------
# Customer Payment History Management
# -----------------------------
class PaymentHistory:
    def __init__(self):
        self.records = []  # Stores tuples: (customer ID, invoice No)

    def add_payment(self, customer, invoice):
        self.records.append((customer.customer_id, invoice.invoice_no))

    def display_history(self):
        print("\nCustomer Payment History:")
        for customer_id, invoice_no in self.records:
            print(f"Customer ID: {customer_id} | Invoice No: {invoice_no}")

# -----------------------------
# Main Method
# -----------------------------
def main():
    # Store products and customers
    products = {}
    customers = {}
    history = PaymentHistory()

    # --- Add Products ---
    n_products = int(input("Enter number of products to add: "))
    for _ in range(n_products):
        product_id = input("Enter Product ID: ")
        name = input("Enter Product Name: ")
        unit_price = float(input("Enter Unit Price: "))
        quantity = int(input("Enter Quantity: "))
        products[product_id] = Product(product_id, name, unit_price, quantity)
        print("Product added!\n")

    # --- Add Customers ---
    n_customers = int(input("Enter number of customers to add: "))
    for _ in range(n_customers):
        customer_id = input("Enter Customer ID: ")
        gender = input("Enter Gender: ")
        name = input("Enter Name: ")
        loyalty_points = int(input("Enter Loyalty Points: "))
        promotions = input("Enter Promotions: ")
        contact_no = input("Enter Contact No: ")
        customers[customer_id] = Customer(customer_id, gender, name, loyalty_points, promotions, contact_no)
        print("Customer added!\n")

    # --- Create Invoice ---
    invoice_no = input("Enter Invoice Number: ")
    customer_id = input("Enter Customer ID for this invoice: ")
    
    if customer_id not in customers:
        print("Customer not found!")
        return
    customer = customers[customer_id]

    purchased_products = []
    while True:
        product_id = input("Enter Product ID to add to invoice (or 'done' to finish): ")
        if product_id.lower() == 'done':
            break
        if product_id not in products:
            print("Product not found!")
            continue
        qty = int(input("Enter Quantity: "))
        purchased_products.append((products[product_id], qty))

    invoice = Invoice(invoice_no, customer, purchased_products)
    invoice.display_invoice()

    # --- Add to Payment History ---
    history.add_payment(customer, invoice)
    history.display_history()

# -----------------------------
# Run the Program
# -----------------------------
if __name__ == "__main__":
    main()
