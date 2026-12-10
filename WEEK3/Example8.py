#Profit loss of a trader.
#                    Test Cases
#Sr.no            Input                Expected Output
#1         SJ_323
#          3534 56456 -2432 0             57558
#2         PK_874
#          9878 32 798 131 14 0           10853
#3         VM_578
#          -214 -24 -4543 8322 0           3541
#4         AT_194
#          242 -2412 20 0                  -2150
#5         -1                              

empID = input('Enter employee ID:')
while(empID != '-1'):
    trade = int(input('Enter the trade amount:'))
    profit_loss = 0
    while(trade!=0):
        profit_loss = profit_loss + trade
        trade = int(input('Enter the trade amount:'))
    print(f'Profit/Loss for {empID} is {profit_loss}')
    empID = input('\nEnter employee ID:')