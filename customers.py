from database import cursor, connection

def add_customer():
    name = input("Enter Customer Name: ")
    phone = input("Enter Phone Number: ")

    query = """
    INSERT INTO Customers (customer_name, phone)
    VALUES (%s, %s)
    """

    values = (name, phone)

    cursor.execute(query, values)
    connection.commit()

    print("Customer added successfully!")


def view_customers():
    cursor.execute("SELECT * FROM Customers")

    customers = cursor.fetchall()

    if not customers:
        print("No customers found.")
        return

    for customer in customers:
        print(customer)


def update_customer():
    view_customers()

    customer_id = int(input("Enter Customer ID: "))
    new_name = input("Enter New Name: ")
    new_phone = input("Enter New Phone Number: ")

    query = """
    UPDATE Customers
    SET customer_name=%s,
        phone=%s
    WHERE customer_id=%s
    """

    values = (new_name, new_phone, customer_id)

    cursor.execute(query, values)
    connection.commit()

    print("Customer updated successfully!")


def delete_customer():
    view_customers()

    customer_id = int(input("Enter Customer ID to delete: "))

    query = "DELETE FROM Customers WHERE customer_id=%s"

    values = (customer_id,)

    cursor.execute(query, values)
    connection.commit()

    print("Customer deleted successfully!")