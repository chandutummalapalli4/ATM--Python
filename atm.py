print("==== ATM MENU ====")
print("1. Check Balance")
print("2. Deposit")
print("3. Withdraw")
print("4. Exit")
balance = 100000
choice = int(input("Enter your choice: "))
if choice == 1:
    print("Balance:", balance)
elif choice == 2:
    amount = int(input("Enter Your Deposit Amount:"))
    balance = amount + balance
    print("Deposited Successfully")
    print("Updated Balance:", balance)
elif choice == 3:
    withdraw = int(input("Enter Withdraw Amount:"))
    if withdraw % 100 != 0:
        print("Enter multiples of 100")
    elif withdraw > balance:
        print("Insufficient Balance")
    else:
        balance -= withdraw
        print("Withdraw Successfully")
        print("Updated Balance:", balance)
elif choice == 4:
    print("Exit")
else:
    print("Invalid choice")

