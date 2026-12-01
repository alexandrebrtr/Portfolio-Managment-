assets = 1850000
liabilities = 850000
cash = 250000
risk_free_rate = 0.02

def free_cashflow(assets, liabilities, cash):
  return assets - liabilities + cash
result = free_cashfow(assets, liabilities, cash)
print(f'free_cashflow: {result:,.2f}''€')
