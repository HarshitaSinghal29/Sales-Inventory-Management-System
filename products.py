from database import cursor, connection

def view_products():
    cursor.execute("SELECT * FROM Products")
    products = cursor.fetchall()

    for product in products:
        print(product)

def add_product() :
    name = input("Enter the Product name: ")
    category = input("Enter Category: ")
    price = float(input("Enter Price: "))
    stock = int(input("Enter Stock: "))

    query = """
    INSERT INTO Products (product_name, category, price, stock)
    VALUES (%s, %s, %s, %s)
    """
    values = (name, category, price, stock)

    cursor.execute(query, values)
    connection.commit()

    print("Product added succesfully!")

def update_product():
    product_id = int(input("Enter Product ID: "))
    new_price = float(input("Enter New Price: "))
    new_stock = int(input("Enter New Stock: "))

    query = """
    UPDATE Products
    SET price = %s,
        stock = %s
    WHERE product_id = %s
    """

    values = (new_price, new_stock, product_id)

    cursor.execute(query, values)
    connection.commit()

    print("Product updated successfully!")

def delete_product():
    view_products()

    product_id = int(input("Enter Product ID to delete: "))

    query = "DELETE FROM Products WHERE product_id = %s"

    values = (product_id,)

    cursor.execute(query, values)
    connection.commit()

    print("Product deleted successfully!")