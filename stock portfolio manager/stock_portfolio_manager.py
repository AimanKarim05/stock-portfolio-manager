class Stock:

    currency = "USD"
    market = "NASDAQ"

    def __init__(self,name, symbol, price, shares):
        self.name = name
        self.symbol = symbol
        self.__price = price
        self.__shares = shares

    @property
    def price(self):
        return self.__price

    @price.setter
    def price(self, new_price):
        if new_price <= 0:
            print("Invalid price")
        else:
            self.__price = new_price
    
    @property
    def shares(self):
        return self.__shares

    @shares.setter
    def shares(self, new_shares):
        if new_shares < 0:
            print("Invalid value")
        else:
            self.__shares = new_shares
    
    def display_info(self):
        print(self.name)
        print(self.symbol)
        print(self.__price)
        print(self.__shares)
        print(self.currency)

    def calculate_value(self):
        invesment_value = self.__price * self.__shares
        return invesment_value

    def buy_shares(self, amount):
        #print(self.__shares + amount) returns the addition but does not actually update the added value
        if amount <= 0:
            return "Invalid amount"
        else:
            self.__shares = self.__shares + amount

    def sell_shares(self, amount):
        if amount <= 0:
            return "Invalid amount"
        elif amount > self.__shares:
            return "Invalid amount"
        else:
            self.__shares = self.__shares - amount

    def update_price(self, new_price):
        if new_price <= 0:
            return "Invalid amount"
        else:
            self.__price = new_price
            return self.__price
    
    def set_shares(self, new_shares):
        if new_shares < 0:
            return "Invalid amount"
        self.__shares = new_shares

class Portfolio:

    def __init__(self, owner):
        self.owner = owner
        self.stocks = []

    def add_stock(self, stock):
        self.stocks.append(stock)
        print(stock.name, "added to portfolio")

    def display_stocks(self):
        for stock in self.stocks:
            print(stock.symbol, stock.calculate_value()) # stock. enters the stock class

    def calculate_total(self):
        total = 0
        for stock in self.stocks:
            total = total + stock.calculate_value()
        return total        

    def search_stock(self, symbol):
        for stock in self.stocks:
            if symbol == stock.symbol:
                return stock
        else:
            return None

    def remove_stock(self, symbol):
        stock = self.search_stock(symbol)

        if stock is not None:
            self.stocks.remove(stock)
            print(stock.name, "removed from portfolio")
        else:
            print("Stock not found")

class DividendStocks(Stock):
    """
    Inheritance allows a new class to reuse the methods
    and attributes of an existing class without having
    to rewrite them. The new class can also have its
    own additional methods and attributes.
    """

    def calculate_dividend(self, dividend_per_share):
        dividend = self.shares * dividend_per_share
        return dividend 

# CREATE OBJECTS (Constructor Test)
my_portfolio = Portfolio("Aiman")

stock1 = Stock("Apple", "AAPL", 200, 10)
stock2 = Stock("Microsoft", "MSFT", 400, 5)
stock3 = Stock("Nvidia", "NVDA", 150, 12)
stock4 = DividendStocks("Coca-Cola", "KO", 60, 20)

# STOCK CLASS TESTS

# Display information
stock1.display_info()

# Calculate investment value
print(stock1.calculate_value())

# Buy shares
stock1.buy_shares(5)

# Sell shares
stock1.sell_shares(3)

# Update price
stock1.update_price(250)

# Set shares
stock1.set_shares(20)

# Price getter
print(stock1.price)

# Price setter
stock1.price = 350

# Shares getter
print(stock1.shares)

# Shares setter
stock1.shares = 25

# PORTFOLIO CLASS TESTS

# Add stocks
my_portfolio.add_stock(stock1)
my_portfolio.add_stock(stock2)
my_portfolio.add_stock(stock3)
my_portfolio.add_stock(stock4)

# Display all stocks
my_portfolio.display_stocks()

# Calculate total portfolio value
print(my_portfolio.calculate_total())

# Search for a stock
print(my_portfolio.search_stock("AAPL").name)

# Remove a stock
my_portfolio.remove_stock("MSFT")

# INHERITANCE TESTS

# Inherited buy method
stock4.buy_shares(1)

# Inherited calculate value method
print(stock4.calculate_value())

# Child class's own method
print(stock4.calculate_dividend(2))

# VALIDATION TESTS

stock1.price = -100
stock1.shares = -5

print(stock1.buy_shares(-10))
print(stock1.sell_shares(999))
print(stock1.update_price(-50))
print(stock1.set_shares(-10))

print(stock1.price)
print(stock1.shares)

print(stock1.calculate_value())
