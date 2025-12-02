from atm import Machine

def bank():
    account = Machine()

    print("print welcome to our bank. select your transaction type below")

    print("\n1. Check Balance")
    print("2. Deposit")
    print("3. withdraw cash")
    print("4. End transaction")

    while True:
        choice = input("Enter choice: ")

        if choice == '1':
            account.display_balance()
        elif choice =='2':
                amount = float(input("Enter an amount to deposit"))
                account.deposit(amount)
        elif choice =='3':
                amount = float(input("Enter amount: "))
                account.withdraw(amount)
        elif choice =='4':
                print("Thank you for banking with us")
                break
        else:
                print("Invalid entry")
                continue
bank()                        
