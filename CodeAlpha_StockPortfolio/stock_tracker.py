
# Stock Portfolio Tracker

# Dictionary containing stock prices
stock_prices = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOGL": 140,
    "MSFT": 400,
    "AMZN": 190
}

print("================================")
print("     STOCK PORTFOLIO TRACKER")
print("================================")

# Display available stocks
print("\nAvailable Stocks:")

for stock, price in stock_prices.items():
    print(stock, ":", price)

# Store user investments
portfolio = {}

while True:
    stock = input("\nEnter stock name (or 'done' to finish): ").upper()

    if stock == "DONE":
        break

    if stock not in stock_prices:
        print("Stock not available!")
        continue

    try:
        quantity = int(input("Enter quantity: "))

        if quantity <= 0:
            print("Please enter a positive quantity.")
            continue

        portfolio[stock] = portfolio.get(stock, 0) + quantity

        print("Stock added successfully!")

    except ValueError:
        print("Please enter a valid number.")

# Calculate total investment
total_investment = 0

print("\n========== PORTFOLIO SUMMARY ==========")

for stock, quantity in portfolio.items():

    price = stock_prices[stock]
    investment = price * quantity

    total_investment += investment

    print("\nStock Name:", stock)
    print("Quantity:", quantity)
    print("Price:", price)
    print("Investment:", investment)

print("\n=======================================")
print("Total Investment:", total_investment)
print("=======================================")

# Save portfolio to a text file
with open("portfolio.txt", "w") as file:

    file.write("STOCK PORTFOLIO SUMMARY\n")
    file.write("=======================\n")

    for stock, quantity in portfolio.items():
        investment = stock_prices[stock] * quantity

        file.write(
            f"{stock} | Quantity: {quantity} | "
            f"Price: {stock_prices[stock]} | "
            f"Investment: {investment}\n"
        )

    file.write(f"\nTotal Investment: {total_investment}")

print("\nPortfolio saved successfully!")
