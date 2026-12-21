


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


def calculate_category_totals(items):
    totals = {}

    for product in items:
        category = product["category"]
        value = product["quantity"] * product["price"]

        if category in totals:
            totals[category] = totals[category] + value
        else:
            totals[category] = value

    return totals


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

low_stock_items = [
    product for product in inventory
    if product["quantity"] < 20
]

category_totals = calculate_category_totals(low_stock_items)

save_report("restock_report.txt", low_stock_items, category_totals)

print("Report created successfully!")
print("Open restock_report.txt to see the result.")
