# 📦 Warehouse Inventory Audit System

## 📌 Project Description

The **Warehouse Inventory Audit System** is a Python-based project designed to manage and analyze the stock records of a small warehouse. It reads product information from a text file (`inventory.txt`), identifies products with low stock quantities, calculates the total monetary value of low-stock items according to their categories, and generates a restock report in a separate text file (`restock_report.txt`).

The main objective of this project is to simplify the inventory auditing process, identify products that need restocking, and help maintain proper stock records.

## ✨ Features

1. **Read Inventory Records:** Reads product details from `inventory.txt`, including product name, category, stock quantity, and unit price.

2. **Data Parsing:** Converts the inventory records into a list of dictionaries for easy data management and processing.

3. **Low Stock Detection:** Identifies products having a stock quantity of less than 20 units using list comprehension.

4. **Category-wise Value Calculation:** Calculates the total monetary value of low-stock products in each category using quantity × unit price.

5. **Automatic Report Generation:** Creates a `restock_report.txt` file containing low-stock alerts and category-wise inventory values.

6. **File Handling:** Uses Python file handling operations to read inventory data and write the final report.

7. **Simple and Efficient:** Uses basic Python concepts such as functions, lists, dictionaries, loops, conditional statements, and list comprehension.

## 🛠️ Technologies Used

- **Programming Language:** Python
- **Data Structures:** Lists and Dictionaries
- **File Handling:** Text File Handling
- **Concepts Used:** Functions, Loops, Conditional Statements, Type Conversion and List Comprehension
- **IDE:** Python IDLE / Visual Studio Code

## 📂 Project Structure

Warehouse_Inventory_Audit/
│
├── Warehouse_inventory_audit.py
├── inventory.txt
├── restock_report.txt
└── README.md
```

## ▶️ Run Instructions

Follow these steps to execute the project:

**Step 1: Install Python**

Download and install Python from the official website:

https://www.python.org/downloads/

**Step 2: Clone the Repository**

Open the terminal and execute:

git clone YOUR_GITHUB_REPOSITORY_URL

**Step 3: Open the Project Folder**


cd Warehouse-Inventory-Audit


**Step 4: Prepare the Inventory File**

Create a text file named `inventory.txt` in the project folder and enter the inventory records.
**Step 5: Run the Python Program**

Execute the following command:

python Warehouse_inventory_audit.py


**Step 6: Check the Generated Report**

After successful execution, the program generates a file named `restock_report.txt` containing the low-stock alerts and category-wise monetary values.
