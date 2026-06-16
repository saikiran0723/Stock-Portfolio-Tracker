# Hardcoded stock prices
stock_prices = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOGL": 150,
    "MSFT": 400
}

total_investment = 0

print("=== Stock Portfolio Tracker ===")

while True:
    stock_name = input("Enter stock name (or 'done' to finish): ").upper()

    if stock_name == "DONE":
        break

    if stock_name not in stock_prices:
        print("Stock not found!")
        continue

    quantity = int(input("Enter quantity: "))

    investment = stock_prices[stock_name] * quantity
    total_investment += investment

    print(f"Investment in {stock_name}: ${investment}")

print("\nTotal Investment Value: $", total_investment)

file = open("portfolio.txt", "w")
file.write(f"Total Investment Value: ${total_investment}")
file.close()

print("Result saved to portfolio.txt")