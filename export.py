import csv
from database import cursor

def export_sales():

    query = """
    SELECT
        Sales.sale_id,
        Customers.customer_name,
        Products.product_name,
        Sale_Items.quantity,
        Sale_Items.price,
        Sales.total_amount,
        Sales.sale_date

    FROM Sales

    JOIN Customers
    ON Sales.customer_id = Customers.customer_id

    JOIN Sale_Items
    ON Sales.sale_id = Sale_Items.sale_id

    JOIN Products
    ON Sale_Items.product_id = Products.product_id
    """

    cursor.execute(query)

    rows = cursor.fetchall()

    with open("sales_report.csv", "w", newline="") as file:

        writer = csv.writer(file)

        writer.writerow([
            "Sale ID",
            "Customer Name",
            "Product",
            "Quantity",
            "Price",
            "Total Amount",
            "Sale Date"
        ])

        writer.writerows(rows)

    print("Sales report exported successfully!")