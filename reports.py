from database import cursor

def total_revenue():

    query = """
    SELECT SUM(total_amount)
    FROM Sales
    """

    cursor.execute(query)

    revenue = cursor.fetchone()

    print("Total Revenue =", revenue[0])

def daily_sales():

    query = """
    SELECT sale_date,
           SUM(total_amount)
    FROM Sales
    GROUP BY sale_date
    """

    cursor.execute(query)

    result = cursor.fetchall()

    for row in result:
        print(row)

def best_selling_products():

    query = """
    SELECT Products.product_name,
           SUM(Sale_Items.quantity)

    FROM Sale_Items

    JOIN Products

    ON Products.product_id = Sale_Items.product_id

    GROUP BY Products.product_name

    ORDER BY SUM(Sale_Items.quantity) DESC
    """

    cursor.execute(query)

    result = cursor.fetchall()

    for row in result:
        print(row)

def low_stock():

    query = """
    SELECT product_name,
           stock

    FROM Products

    WHERE stock < 20
    """

    cursor.execute(query)

    result = cursor.fetchall()

    for row in result:
        print(row)