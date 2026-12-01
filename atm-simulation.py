
print("=" * 40)
print("             WELCOME TO ATM")
print("=" * 40)

# Account Database

Accounts = {
    "cs1": {
        "unique_id": "2456",
        "type": "Saving",
        "name": "Aum Lakhani",
        "pin": "1234",
        "mobile": "7778932221",
        "balance": 10000
    },

    "cs2": {
        "unique_id": "1234",
        "type": "Saving",
        "name": "Lukka Vansh",
        "pin": "3421",
        "mobile": "7778932221",
        "balance": 15000
    },

    "cs3": {
        "unique_id": "6335",
        "type": "Saving",
        "name": "Nishant Chudasama",
        "pin": "0508",
        "mobile": "7778932221",
        "balance": 20000
    },

    "cs4": {
        "unique_id": "4562",
        "type": "Saving",
        "name": "Rajveer Rathod",
        "pin": "1324",
        "mobile": "7778932221",
        "balance": 12000
    }
}


# 1. Find Account

def find_account():

    while True:

        user_id = input("\nEnter your Unique ID: ")

        current_account = None

        for account in Accounts.values():

            if account["unique_id"] == user_id:
                current_account = account
                break

        if current_account is not None:

            print("\nAccount Found Successfully!")
            print("-" * 40)
            print("Welcome,", current_account["name"])
            print("Account Type:", current_account["type"])
            print("-" * 40)

            return current_account

        else:

            print("\nInvalid Unique ID!")

            choice = input("Try again? (y/n): ").lower()

            if choice != "y":
                return None


# 2. PIN Authentication

def verify_pin(account):

    attempts = 3

    while attempts > 0:

        entered_pin = input("Enter your ATM PIN: ")

        if entered_pin == account["pin"]:

            print("\nPIN Verified Successfully!")
            return True

        else:

            attempts -= 1

            print("Incorrect PIN!")
            print("Attempts remaining:", attempts)

    print("\nToo many incorrect attempts.")
    return False


# 3. Check Balance

def check_balance(account):

    print("\n========== BALANCE DETAILS ==========")
    print("Account Holder:", account["name"])
    print("Available Balance: Rs.", account["balance"])
    print("=====================================")


# 4. Withdraw Money

def withdraw_money(account):

    try:

        amount = float(input("\nEnter withdrawal amount: Rs. "))

        if amount <= 0:
            print("Enter a valid positive amount.")

        elif amount > account["balance"]:
            print("Insufficient Balance!")

        else:

            account["balance"] -= amount

            print("\nWithdrawal Successful!")
            print("Withdrawn Amount: Rs.", amount)
            print("Remaining Balance: Rs.", account["balance"])

    except ValueError:

        print("Invalid amount! Enter numbers only.")


# 5. Deposit Money

def deposit_money(account):

    try:

        amount = float(input("\nEnter deposit amount: Rs. "))

        if amount <= 0:

            print("Enter a valid positive amount.")

        else:

            account["balance"] += amount

            print("\nDeposit Successful!")
            print("Deposited Amount: Rs.", amount)
            print("Updated Balance: Rs.", account["balance"])

    except ValueError:

        print("Invalid amount! Enter numbers only.")


# 6. Banking Menu

def banking_menu(account):

    while True:

        print("\n========== BANKING MENU ==========")
        print("1. Check Balance")
        print("2. Withdraw Money")
        print("3. Deposit Money")
        print("4. Back to Main Menu")
        print("==================================")

        choice = input("Enter your choice: ")

        if choice == "4":
            break

        elif choice in ["1", "2", "3"]:

            if verify_pin(account):

                if choice == "1":
                    check_balance(account)

                elif choice == "2":
                    withdraw_money(account)

                elif choice == "3":
                    deposit_money(account)

            else:

                print("Authentication Failed!")
                break

        else:

            print("Invalid Choice! Try again.")


# 7. Change PIN

def change_pin(account):

    print("\n========== CHANGE ATM PIN ==========")

    if not verify_pin(account):

        print("PIN Change Failed!")
        return

    while True:

        new_pin = input("\nEnter New 4-Digit PIN: ")

        if not new_pin.isdigit() or len(new_pin) != 4:

            print("PIN must contain exactly 4 digits.")
            continue

        if new_pin == account["pin"]:

            print("New PIN cannot be the same as old PIN.")
            continue

        confirm_pin = input("Confirm New PIN: ")

        if new_pin == confirm_pin:

            account["pin"] = new_pin

            print("\nPIN Changed Successfully!")
            break

        else:

            print("PINs do not match. Try again.")


# 8. Account Information

def account_information(account):

    print("\n========== ACCOUNT INFORMATION ==========")
    print("Name:", account["name"])
    print("Unique ID:", account["unique_id"])
    print("Account Type:", account["type"])
    print("Mobile Number:", account["mobile"])
    print("==========================================")


# 9. Main Menu

def main_menu(account):

    while True:

        print("\n========== MAIN MENU ==========")
        print("Welcome,", account["name"])
        print("1. Banking")
        print("2. Change PIN")
        print("3. Account Information")
        print("4. Exit")
        print("================================")

        choice = input("Enter your choice: ")

        if choice == "1":

            banking_menu(account)

        elif choice == "2":

            change_pin(account)

        elif choice == "3":

            account_information(account)

        elif choice == "4":

            print("\nThank you for using our ATM!")
            print("Have a nice day!")
            break

        else:

            print("\nInvalid Choice! Please try again.")


# 10. Main Program Execution

current_account = find_account()

if current_account is not None:

    main_menu(current_account)

else:

    print("\nATM Session Ended.")
