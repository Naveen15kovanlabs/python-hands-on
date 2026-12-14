account_balance = 4500
withdrawal_amount = 3000

if withdrawal_amount <= account_balance:
    account_balance -= withdrawal_amount
    print("Transaction successful")
    print("Remaining Balance:", account_balance)
else:
    print("Insufficient balance")
