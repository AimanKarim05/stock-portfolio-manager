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

my_portfolio = Portfolio("Aiman")

stock1 = Stock("Apple", "AAPL", 200, 10)
stock2 = Stock("Microsoft", "MSFT", 400, 5)
stock3 = Stock("Nvidia", "NVDA", 150, 12)

portfolio = [stock1, stock2, stock3]

my_portfolio = Portfolio("Aiman")

my_portfolio.add_stock(stock1)
my_portfolio.add_stock(stock2)
my_portfolio.add_stock(stock3)

#==========================================

stock1.price = 350
stock1.shares = 25

print(stock1.price)
print(stock1.shares)

stock1.price = -100
stock1.shares = -5

print(stock1.price)
print(stock1.shares)

print(stock1.calculate_value())
