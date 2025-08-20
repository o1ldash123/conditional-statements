actual_cost = float(input(' please enter the Actual Product Price'
))

saleAmount = float(input(' please enter the sales amount :'))

if (saleAmount > actual_cost) :
 amount = saleAmount - actual_cost
 print('Total Profit = {0}'.format(amount))
else :
 print('No profit !!!')
