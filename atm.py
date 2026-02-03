account_name = "Sameer"
pin = "1234"
balance = 10000
transactions = []

def check_balance():
    print(f"\nCurrent Balance: ₹{balance}")

def withdraw():
    global balance
    amount = int(input("Enter amount to withdraw: ₹"))
    if amount <= balance:
        balance -= amount
        transactions.append(f"Withdrawn ₹{amount}")
        print("Please collect your cash.")
    else:
        print("Insufficient balance.")

def deposit():
    global balance
    amount = int(input("Enter amount to deposit: ₹"))
    balance += amount
    transactions.append(f"Deposited ₹{amount}")
    print("Amount deposited successfully.")

def show_transactions():
    if not transactions:
        print("No transactions yet.")
    else:
        print("\nTransaction History:")
        for t in transactions:
            print("-", t)

# ----- ATM START -----
print("===== Welcome to ATM =====")
print("Account Holder:", account_name)

attempts = 3
while attempts > 0:
    user_pin = input("Enter 4-digit PIN: ")
    if user_pin == pin:
        print("Login successful!\n")
        break
    else:
        attempts -= 1
        print(f"Wrong PIN! Attempts left: {attempts}")

if attempts == 0:
    print("ATM Blocked. Try later.")
else:
    while True:
        print("\n1. Check Balance")
        print("2. Withdraw Money")
        print("3. Deposit Money")
        print("4. Transaction History")
        print("5. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            check_balance()
        elif choice == "2":
            withdraw()
        elif choice == "3":
            deposit()
        elif choice == "4":
            show_transactions()
        elif choice == "5":
            print("Thank you for using ATM.")
            break
        else:
            print("Invalid choice.")
