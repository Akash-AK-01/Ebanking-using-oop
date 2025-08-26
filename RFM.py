import pymysql
import re
from datetime import datetime

# 1. Connect to MySQL
conn = pymysql.connect(
    host="localhost",
    user="root",
    password="1988",          # your MySQL password
    database="rfm_project",   # your DB name
    cursorclass=pymysql.cursors.DictCursor
)
cursor = conn.cursor()

# 2. Create single table (customers + orders)
cursor.execute("""
CREATE TABLE IF NOT EXISTS customer_orders (
    order_id INT PRIMARY KEY AUTO_INCREMENT,
    customer_id INT NOT NULL,
    customer_name VARCHAR(100) NOT NULL,
    email VARCHAR(100),
    phone_number VARCHAR(15),
    order_date DATE NOT NULL,
    order_amount DECIMAL(10, 2) NOT NULL
);
""")

# Regex patterns
email_pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
phone_pattern = r'^\+?[0-9]{10,13}$'   # allows +91 or just 10-digit numbers

# 3. Take manual input from user
n = int(input("Enter number of orders you want to insert: "))

for i in range(n):
    print(f"\nEnter details for Order {i+1}:")

    customer_id = int(input("Customer ID: "))
    customer_name = input("Customer Name: ")

    # Email validation
    email = input("Email: ")
    while not re.match(email_pattern, email):
        print("❌ Invalid email format. Try again.")
        email = input("Email: ")

    # Phone validation
    phone_number = input("Phone Number: ")
    while not re.match(phone_pattern, phone_number):
        print("❌ Invalid phone number. Enter 10–13 digits (with or without +).")
        phone_number = input("Phone Number: ")

    # Order Date validation
    order_date = input("Order Date (YYYY-MM-DD): ")
    while True:
        try:
            datetime.strptime(order_date, "%Y-%m-%d")
            break
        except ValueError:
            print("❌ Invalid date format. Please enter in YYYY-MM-DD format.")
            order_date = input("Order Date (YYYY-MM-DD): ")

    order_amount = float(input("Order Amount: "))

    # Insert directly into single table
    insert_query = """
    INSERT INTO customer_orders 
    (customer_id, customer_name, email, phone_number, order_date, order_amount)
    VALUES (%s, %s, %s, %s, %s, %s)
    """
    cursor.execute(insert_query, (customer_id, customer_name, email, phone_number, order_date, order_amount))

# 4. Commit changes
conn.commit()
print("\n✅ Data inserted successfully into single table!")

# 5. Close connection
cursor.close()
conn.close()
