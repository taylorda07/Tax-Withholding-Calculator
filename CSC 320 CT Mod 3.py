# Weekly Tax Withholding Calculator

print('weekly tax withholding calculator')
print('--------------------------------')

weekly_income = float(input('enter weekly income: $'))

if weekly_income < 500:
    tax_rate = 0.10
elif weekly_income < 1500:
    tax_rate = 0.15
elif weekly_income < 2500:
    tax_rate = 0.20
else:
    tax_rate = 0.30

tax_withholding = weekly_income * tax_rate

print('\nResults')
print('-------')
print(f'Weekly Income: ${weekly_income:,.2f}')
print(f'Tax Rate: {tax_rate * 100:.0f}%')
print(f'Weekly Tax Withholding: ${tax_withholding:,.2f}')

