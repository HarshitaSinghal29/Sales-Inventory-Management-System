from products import add_product, view_products, update_product, delete_product
from customers import add_customer, view_customers, update_customer, delete_customer
from sales import make_sale
from reports import total_revenue, daily_sales, best_selling_products, low_stock
from export import export_sales

while True:
    print("\n===== SALES & INVENTORY MANAGEMENT SYSTEM =====")
    print("PRODUCT MENU")
    print("1. Add Product")
    print("2. View Products")
    print("3. Update Product")
    print("4. Delete Product")
    print()
    print("CUSTOMER MENU")
    print("5. Add Customer")
    print("6. View Customers")
    print("7. Update Customer")
    print("8. Delete Customer")
    print()
    print("SALES")
    print("9. Make Sale")
    print()
    print("REPORT MENU")
    print("10. Total Revenue")
    print("11. Daily Sales")
    print("12. Best Selling Products")
    print("13. Low Stock Products")
    print()
    print("EXPORT MENU")
    print("14. Export Sales Report")
    print()
    print("EXIT MENU")
    print("15. Exit")

    choice = input("Enter your choice: ").strip()

    if choice == "1":
        add_product()
    elif choice == "2":
        view_products()
    elif choice == "3":
        update_product()
    elif choice == "4":
        delete_product()
    elif choice == "5":
        add_customer()
    elif choice == "6":
        view_customers()
    elif choice == "7":
        update_customer()
    elif choice == "8":
        delete_customer()
    elif choice == "9":
        make_sale()
    elif choice == "10":
        total_revenue()
    elif choice == "11":
        daily_sales()
    elif choice == "12":
        best_selling_products()
    elif choice == "13":
        low_stock()
    elif choice == "14":
        export_sales()
    elif choice == "15":
        print("Thank you for using the system.")
        break
    else:
        print("Invalid Choice!")