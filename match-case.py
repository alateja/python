##Bill Generation by using match-case
bill=30000
# options=('phonepay','credit card','cash','gpay','paytm')
# bank=('hdfc','icici','axis','sbi')
# hdfc-5% off,icici-4% off,axis-3% off,sbi-2% off
options=input()
bank=input()
match options:
    case'credit card':
        match bank:
            case 'hdfc':
                print("bill is:",bill-(bill * 0.05))
            case 'icici':
                print("bill is:",bill-(bill * 0.04))
            case 'axis':
                print("bill is:",bill-(bill * 0.03))
            case 'sbi':
                print("bill is:",bill-(bill * 0.02))
            case _:
                print("no discount and bill is:",bill)
    case _:
        print(bill)
