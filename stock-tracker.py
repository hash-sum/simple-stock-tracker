def stock_tracker():
    # Step 1: Hardcoded dictionary of stock prices
    stock_prices = {
        "AAPL": 180, 
        "TSLA": 250, 
        "GOOGL": 140, 
        "AMZN": 130
    }
    
    total_investment = 0.0
    portfolio = {} # To keep track of what the user bought for the text file
    
    print("Welcome to the Stock Portfolio Tracker!")
    print(f"Available stocks to track: {', '.join(stock_prices.keys())}")
    
    # Step 2: Loop for user input
    while True:
        # We use .upper() so 'aapl' matches 'AAPL' in our dictionary
        stock_name = input("\nEnter the stock name (or type 'done' to finish): ").strip().upper()
        
        if stock_name == 'DONE':
            break
            
        if stock_name not in stock_prices:
            print("Sorry, that stock is not in our database. Please choose from the available list.")
            continue
            
        try:
            quantity = float(input(f"Enter the quantity of {stock_name} shares: "))
        except ValueError:
            print("Invalid input. Please enter a number for the quantity.")
            continue
            
        # Step 3: Basic arithmetic
        cost = stock_prices[stock_name] * quantity
        total_investment += cost
        
        # Keep track of the shares for our summary
        portfolio[stock_name] = portfolio.get(stock_name, 0) + quantity
        print(f"Added {quantity} shares of {stock_name} at ${stock_prices[stock_name]} each.")
        
    # Step 4: Display total investment
    print("\n--- Portfolio Summary ---")
    print(f"Total Investment Value: ${total_investment:.2f}")
    
    # Optional Step: Save to a .txt file
    save_file = input("\nWould you like to save this summary to a text file? (yes/no): ").strip().lower()
    if save_file == 'yes' or save_file == 'y':
        # Using "w" opens the file in write mode, creating it if it doesn't exist
        with open("portfolio_summary.txt", "w") as file:
            file.write("--- Portfolio Summary ---\n")
            for stock, qty in portfolio.items():
                file.write(f"{stock}: {qty} shares\n")
            file.write(f"Total Investment Value: ${total_investment:.2f}\n")
        print("Success! Your portfolio has been saved to 'portfolio_summary.txt'.")

# Run the program
stock_tracker()