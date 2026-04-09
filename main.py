import pandas as pd
import matplotlib.pyplot as plt

file = "inventory.csv"

# Load CSV file
try:
    inventory = pd.read_csv(file)
except:
    inventory = pd.DataFrame(columns=[
        "Product_ID","Product_Name","Category","Unit_Price",
        "Stock_Quantity","Warranty_Period","Manufacturing_Date",
        "Expiry_Date","Supplier_Name"
    ])


# Save CSV
def save_data():
    inventory.to_csv(file, index=False)


# Add Product
def add_product():
    global inventory

    data = {
        "Product_ID": input("Product ID: "),
        "Product_Name": input("Product Name: "),
        "Category": input("Category: "),
        "Unit_Price": float(input("Unit Price: ")),
        "Stock_Quantity": int(input("Stock Quantity: ")),
        "Warranty_Period": input("Warranty Period: "),
        "Manufacturing_Date": input("Manufacturing Date: "),
        "Expiry_Date": input("Expiry Date: "),
        "Supplier_Name": input("Supplier Name: ")
    }

    inventory.loc[len(inventory)] = data
    save_data()

    print("Product Added Successfully")


# View Inventory
def view_inventory():
    print("\nInventory Data\n")
    print(inventory)


# Update Product
def update_product():

    pid = input("Enter Product ID to update: ")

    if pid in inventory["Product_ID"].values:

        new_stock = int(input("New Stock Quantity: "))
        new_price = float(input("New Unit Price: "))

        inventory.loc[inventory["Product_ID"] == pid, "Stock_Quantity"] = new_stock
        inventory.loc[inventory["Product_ID"] == pid, "Unit_Price"] = new_price

        save_data()

        print("Product Updated")

    else:
        print("Product Not Found")


# Delete Product
def delete_product():

    global inventory

    pid = input("Enter Product ID to delete: ")

    if pid in inventory["Product_ID"].values:

        inventory = inventory[inventory["Product_ID"] != pid]

        save_data()

        print("Product Deleted")

    else:
        print("Product Not Found")


# Search Product
def search_product():

    key = input("Enter Product ID or Product Name: ")

    result = inventory[
        (inventory["Product_ID"] == key) |
        (inventory["Product_Name"].str.lower() == key.lower())
    ]

    if result.empty:
        print("Product Not Found")
    else:
        print("\nProduct Details\n")
        print(result.to_string(index=False))


# Low Stock Alert
def low_stock():

    threshold = int(input("Enter stock limit: "))

    low = inventory[inventory["Stock_Quantity"] <= threshold]

    print("\nLow Stock Products\n")

    if low.empty:
        print("No low stock items")
    else:
        print(low)


# Graph
def show_graph():

    if inventory.empty:
        print("No data available")
        return

    plt.figure()

    plt.bar(inventory["Product_Name"], inventory["Stock_Quantity"])

    plt.xlabel("Product Name")
    plt.ylabel("Stock Quantity")
    plt.title("Inventory Stock Levels")

    plt.xticks(rotation=45)

    plt.show()


# Menu
while True:

    print("\nInventory Management System")
    print("1 Add Product")
    print("2 View Inventory")
    print("3 Update Product")
    print("4 Delete Product")
    print("5 Search Product")
    print("6 Low Stock Alert")
    print("7 Show Graph")
    print("8 Exit")

    choice = input("Enter choice: ")

    if choice == "1":
        add_product()

    elif choice == "2":
        view_inventory()

    elif choice == "3":
        update_product()

    elif choice == "4":
        delete_product()

    elif choice == "5":
        search_product()

    elif choice == "6":
        low_stock()

    elif choice == "7":
        show_graph()

    elif choice == "8":
        break

    else:
        print("Invalid choice")