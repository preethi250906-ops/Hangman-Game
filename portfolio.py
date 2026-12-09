import csv
import os

portfolio = {}

def add_stock():
    symbol = input("Enter stock name: ").upper()
    buy_price = float(input("Enter buy price: "))
    quantity = int(input("Enter quantity: "))

    portfolio[symbol] = {
        "buy_price": buy_price,
        "quantity": quantity
    }

    print("Stock added successfully!")

def view_portfolio():
    total = 0

    print("\n--- STOCK PORTFOLIO ---")

    for symbol, data in portfolio.items():
        value = data["buy_price"] * data["quantity"]
        total += value

        print(symbol, "Investment:", value)

    print("Total Investment:", total)

def save_csv():
    with open("portfolio_summary.csv", "w", newline="") as file:
        writer = csv.writer(file)

        writer.writerow(["Stock", "Buy Price", "Quantity"])

        for symbol, data in portfolio.items():
            writer.writerow([
                symbol,
                data["buy_price"],
                data["quantity"]
            ])

    print("CSV file saved successfully!")

while True:
    print("\n1. Add Stock")
    print("2. View Portfolio")
    print("3. Save CSV")
    print("4. Exit")

    choice = input("Enter choice: ")

    if choice == "1":
        add_stock()
    elif choice == "2":
        view_portfolio()
    elif choice == "3":
        save_csv()
    elif choice == "4":
        break
    else:
        print("Invalid choice")