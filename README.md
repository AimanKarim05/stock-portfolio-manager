# Stock Portfolio Manager

A Python-based stock portfolio management system built using Object-Oriented Programming (OOP). The application allows users to manage simulated stock holdings, track investment values, calculate dividends, and organize stocks within a portfolio.

## Features

- Create and manage stock objects.
- Buy and sell shares.
- Update stock prices and quantities.
- Calculate individual investment values.
- Calculate total portfolio value.
- Add, search, display, and remove stocks.
- Calculate dividend payments.
- Validate invalid prices and share quantities.

## Technologies Used

- Python 3
- Object-Oriented Programming (OOP)
- Git and GitHub

## OOP Concepts Implemented

| Concept | Implementation |
|---|---|
| Classes and Objects | Stock, Portfolio, and DividendStocks |
| Constructors | Initialize stock and portfolio attributes |
| Encapsulation | Private price and shares attributes |
| Getters and Setters | Property decorators and data validation |
| Inheritance | DividendStocks inherits from Stock |
| Composition | Portfolio stores multiple stock objects |
| Class Attributes | Shared currency and market attributes |

## Project Structure

```text
stock-portfolio-manager/
├── stock_portfolio_manager.py
└── README.md
```

## How to Run

Make sure Python 3 is installed.

Run the following command in your terminal:

```bash
python stock_portfolio_manager.py
```

No external libraries are required.

## Example Usage

```python
stock1 = Stock("Apple", "AAPL", 200, 10)

my_portfolio = Portfolio("Aiman")
my_portfolio.add_stock(stock1)

stock1.buy_shares(5)

print(stock1.calculate_value())
```

Output:

```text
Apple added to portfolio
3000
```

## Dividend Stock Example

```python
stock4 = DividendStocks("Coca-Cola", "KO", 60, 20)

stock4.buy_shares(1)

print(stock4.calculate_value())
print(stock4.calculate_dividend(2))
```

Output:

```text
1260
42
```

## Testing and Validation

The project includes manual tests for:

- Buying and selling shares
- Updating stock prices
- Adding and removing stocks
- Searching for stocks
- Portfolio value calculations
- Dividend calculations
- Invalid prices and share quantities

## Future Improvements

- SQLite database integration
- Automated unit testing
- Exception handling
- Interactive command-line menu
- Transaction history
- Real-time stock market data integration
- REST API integration

## Project Purpose

This project was developed as a hands-on exercise to strengthen Python programming, object-oriented design, code reusability, and problem-solving skills.

All stock prices and transactions are simulated for educational purposes.

## Author

Aiman Karim
