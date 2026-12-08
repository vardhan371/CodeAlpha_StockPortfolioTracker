stock_prices = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOGL": 140,
    "MSFT": 400,
    "AMZN": 200
}

portfolio = {}

print("================================")
print("     STOCK PORTFOLIO TRACKER")
print("================================")

print("\nAvailable Stocks:")

for stock, price in stock_prices.items():
    print(stock, " : $", price)

while True:

    stock = input("\nEnter stock name (or done): ").upper()

    if stock == "DONE":
        break

    if stock not in stock_prices:
        print("Stock not available!")
        continue

    try:
        quantity = int(input("Enter quantity: "))

        if quantity <= 0:
            print("Enter a positive quantity!")
            continue

    except ValueError:
        print("Please enter a valid number!")
        continue

    portfolio[stock] = portfolio.get(stock, 0) + quantity

# Calculate investment
total = 0

print("\n========== PORTFOLIO SUMMARY ==========")

for stock, quantity in portfolio.items():

    value = stock_prices[stock] * quantity
    total += value

    print(stock, "| Quantity:", quantity,
          "| Value: $", value)

print("---------------------------------------")
print("Total Investment: $", total)

# Save results
with open("portfolio.txt", "w") as file:

    file.write("STOCK PORTFOLIO TRACKER\n")

    for stock, quantity in portfolio.items():
        value = stock_prices[stock] * quantity

        file.write(
            f"{stock} - Quantity: {quantity} "
            f"- Value: ${value}\n"
        )

    file.write(f"\nTotal Investment: ${total}")

print("\nPortfolio saved successfully!")