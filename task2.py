stock_prices = {
    "AAPLE": 180, 
    "TESLA": 250, 
    "GOOGLE": 140, 
    "MSFT": 390,
    "AMAZON": 170
}

portfolio = {}
total_investment = 0

print("Available stocks:", list(stock_prices.keys()))

while True:
    stock = input("\nEnter stock name (or type 'done' to stop): ").upper()
    
    if stock == "DONE":
        break
        
    if stock in stock_prices:
        quantity = int(input(f"How many shares of {stock} do you own? "))
        
        if stock in portfolio:
            portfolio[stock] += quantity
        else:
            portfolio[stock] = quantity
    else:
        print("Stock not recognized. Please pick from the available list.")

print("\n--- Portfolio Summary ---")
for stock in portfolio:
    shares = portfolio[stock]
    price = stock_prices[stock]
    value = shares * price
    total_investment += value
    
    print(f"{stock}: {shares} shares @ ${price} = ${value}")

print(f"\nTotal Investment Value: ${total_investment}")

save_choice = input("\nWould you like to save this to a file? (yes/no): ").lower()

if save_choice == "yes":
    file = open("portfolio_summary.txt", "w")
    file.write("--- Portfolio Summary ---\n")
    
    for stock in portfolio:
        shares = portfolio[stock]
        value = shares * stock_prices[stock]
        file.write(f"{stock}: {shares} shares = ${value}\n")
        
    file.write(f"\nTotal Investment Value: ${total_investment}\n")
    file.close()
    
    print("Successfully saved to portfolio_summary.txt")