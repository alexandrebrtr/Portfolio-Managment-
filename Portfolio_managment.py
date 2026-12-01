# Your financial situation:
assets = 1850000
liabilities = 850000
l_interest = 0.04
l_years = 10
cash = 250000
risk_free_rate = rfr = 0.02
years = 10

# The loop that calculate your net capital by substracting the debt of your asset and cash:
def net_capital(assets, liabilities, cash):
    return assets - liabilities + cash

# The loop that caluclate your monthly payment on your debt with the intered 
def debt_amortization(liabilities, l_interest, l_years):
    t = l_interest / 12
    n = l_years * 12
    return liabilities * t / (1 - (1 + t) ** -n)

# The loop that's going to calculate your net worth in 10 years: 
def capital_in10y(capital, rate, years):
    return capital * (1 + rate) ** years

# Printing your net capital:
fcf = net_capital(assets, liabilities, cash)
print(f'Your net capital is: {fcf:,.2f}''€')

# Printing your Monthly payment and your total debt cost of the interest:
monthly = debt_amortization(liabilities, l_interest, l_years)
debt_cost = monthly * years * 12 - liabilities
print(f'Your monthly payment is: {monthly:,.2f}''€')
print(f'Your total debt cost is: {debt_cost:,.2f}''€')

# Printing your capitalized balance in 10 years
future = capital_in10y(fcf, risk_free_rate, years)
print(f'Your capitalized balance in 10 years is: {future:,.2f}''€')
