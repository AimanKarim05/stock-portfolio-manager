class Stock:

    currency = "USD"
    market = "NASDAQ"

    def __init__(self,name, symbol, price, shares):
        self.name = name
        self.symbol = symbol
        self.price = price
        self.shares = shares

    def display_info(self):
        print(self.name)
        print(self.symbol)
        print(self.price)
        print(self.shares)
        print(self.currency)

    def calculate_value(self):
        invesment_value = self.price * self.shares
        return invesment_value

    def buy_shares(self, amount):
        #print(self.shares + amount) returns the addition but does not actually update the added value
        if amount <= 0:
            return "Invalid amount"
        else:
            self.shares = self.shares + amount

    def sell_shares(self, amount):
        if amount <= 0:
            return "Invalid amount"
        elif amount > self.shares:
            return "Invalid amount"
        else:
            self.shares = self.shares - amount

    def update_price(self, new_price):
        if new_price <= 0:
            return "Invalid amount"
        else:
            self.price = new_price
            return self.price


class Portfolio:
    stocks = []
    def __init__(self, owner):
        self.owner = owner
        self.stocks = []

    def add_stock(self, stock):
        self.stocks.append(stock)
        print(stock.name, "added to portfolio")

my_portfolio = Portfolio("Aiman")

stock1 = Stock("Apple", "AAPL", 200, 10)
stock2 = Stock("Microsoft", "MSFT", 400, 5)
stock3 = Stock("Nvidia", "NVDA", 150, 12)

portfolio = [stock1, stock2, stock3]

# total = 0 

# for stock in portfolio:
#     if stock.price > 180:
#         print(stock.symbol, stock.calculate_value()) #n (stock) is created for stocks in portfollio
#         total = total + stock.calculate_value()

# print("Total portfolio value: ", total)

