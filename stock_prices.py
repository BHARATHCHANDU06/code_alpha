stock_prices={
    "AAPL":180,
    "TSLA":250,
    "GOOGL":170,
    "AMZN":200,
    "MSFT":420,
}
total_investment=0
print("===STOCK PORTFOLIO TRACKER===")
while True:
    print("\nAvailable Stocks:")
    print("AAPL - $180")
    print("TSLA - $250")
    print("GOOGL - $170")
    print("AMZN - $200")
    print("MSFT - $420")
    stock_name=input("\nEnter stock name (or type 'done'): ").upper()
    if stock_name == "DONE":
        break
    if stock_name not in stock_prices:
        print("Stock not found. Please choose from the available stocks.")
        continue
    try:
        quantity=int(input("Enter quantity:"))
        if quantity <=0:                                           
            print("Quantity must be greater than zero.")
            continue
    except ValueError:
        print("Please enter a valid number.")
        continue
    price =stock_prices[stock_name]
    investment=price*quantity
    total_investment+=investment
    print("Stock:",stock_name)
    print("Price:",price)
    print("Quantity:",quantity)
    print("Investment:",investment)
    print("===PORTFOLIO SUMMARY===")
    print("Total Investment: $",total_investment)
    with open("portfolio.txt","w")as file:
        file.write("Stock Portfolio Summary\n")
        file.write("================\n")
        file.write("Total Investment: $"+ str(total_investment))
    print("Portfolio saved to portfolio.txt")
