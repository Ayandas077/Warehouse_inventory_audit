


def load_inventory(filename):
    items = []

    with open(filename, "r") as file:
        for line in file:
            line = line.strip()

            if line:
                parts = line.split(",")

                product = {
                    "name": parts[0],
                    "category": parts[1],
                    "quantity": int(parts[2]),
                    "price": float(parts[3])
                }

                items.append(product)

    return items



def get_low_stock_items(items):

    low_stock_items = [
        product for product in items
        if product["quantity"] < 20
    ]

    return low_stock_items



def calculate_category_totals(items):

    category_totals = {}

    for product in items:
        category = product["category"]

        total_value = product["quantity"] * product["price"]

        if category in category_totals:
            category_totals[category] += total_value
        else:
            category_totals[category] = total_value

    return category_totals




def save_report(filename, low_stock_list, category_totals):

    with open(filename, "w") as file:

        file.write("LOW STOCK ALERTS (Quantity below 20):\n")

        for product in low_stock_list:

           file.write(
                f"- {product['name']} ({product['category']}): "
                f"{product['quantity']} left\n"
            )

        file.write("\nLOW STOCK VALUE BY CATEGORY:\n")

        for category in category_totals:
            file.write(
                f"- {category}: ${category_totals[category]:.2f}\n"
            )



inventory = load_inventory("inventory.txt")

low_stock_items = get_low_stock_items(inventory)

category_totals = calculate_category_totals(low_stock_items)

save_report("restock_report.txt", low_stock_items, category_totals)

print("Warehouse Inventory Audit completed successfully!")
print("Restock report generated: restock_report.txt")
