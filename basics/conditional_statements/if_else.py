account_balance = int(input("enter your account balance: "))
withdrawal_amount =int(input("enter the amount you want to withdraw: "))

if withdrawal_amount <= account_balance:
    account_balance -= withdrawal_amount
    print("Transaction successful")
    print("Remaining Balance:", account_balance)
else:
    print("Insufficient balance")
