from datetime import datetime
from database import cursor, connection
from products import view_products
from customers import view_customers

def make_sale():

    view_customers()
    customer_id = int(input("Enter Customer ID: "))

    query = "SELECT * FROM Customers WHERE customer_id = %s"

    cursor.execute(query, (customer_id,))

    customer = cursor.fetchone()

    if customer is None:
        print("Customer not found!")
        return

    view_products()
    product_id = int(input("Enter Product ID: "))

    quantity = int(input("Enter Quantity: "))

    query = """
    SELECT price, stock
    FROM Products
    WHERE product_id=%s
    """

    cursor.execute(query, (product_id,))

    product = cursor.fetchone()

    if product is None:
        print("Product not found!")
        return

    price = product[0]
    stock = product[1]

    if quantity > stock:
        print("Insufficient stock!")
        return

    total = price * quantity

    print("Total Bill =", total)

    query = """
    INSERT INTO Sales(customer_id, sale_date, total_amount)
    VALUES(%s, CURDATE(), %s)
    """

    values = (customer_id, total)

    cursor.execute(query, values)
    connection.commit()

    sale_id = cursor.lastrowid

    query = """
    INSERT INTO Sale_Items
    (sale_id, product_id, quantity, price)
    VALUES(%s, %s, %s, %s)
    """

    values = (sale_id, product_id, quantity, price)

    cursor.execute(query, values)
    connection.commit()

    query = """
    UPDATE Products
    SET stock = stock - %s
    WHERE product_id = %s
    """

    values = (quantity, product_id)

    cursor.execute(query, values)
    connection.commit()

    query = """
    SELECT customer_name
    FROM Customers
    WHERE customer_id = %s
    """

    cursor.execute(query, (customer_id,))
    customer = cursor.fetchone()

    query = """
    SELECT product_name
    FROM Products
    WHERE product_id = %s
    """

    cursor.execute(query, (product_id,))
    product_name = cursor.fetchone()[0]

    today = datetime.now().strftime("%d-%m-%Y")

    print("\n========================================")
    print("      SALES & INVENTORY SYSTEM")
    print("========================================")

    print(f"Customer : {customer[0]}")
    print(f"Date     : {today}")

    print("----------------------------------------")
    print(f"{'Product':<25}{'Qty':<8}{'Price'}")
    print("----------------------------------------")

    print(f"{product_name:<25}{quantity:<8}{price}")

    print("----------------------------------------")
    print(f"Total Amount : ₹{total}")
    print("========================================")
    print("Sale completed successfully!")