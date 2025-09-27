import json
import os
import random

# File to store accounts
FILE_NAME = "bank_accounts.json"

# Load accounts from file
def load_accounts():
    if not os.path.exists(FILE_NAME):
        return {}
    with open(FILE_NAME, "r") as f:
        return json.load(f)

# Save accounts to file
def save_accounts(accounts):
    with open(FILE_NAME, "w") as f:
        json.dump(accounts, f, indent=4)

# Generate unique account number
def generate_account_number(accounts):
    while True:
        acc_num = str(random.randint(1000000000, 9999999999))  # 10-digit number
        if acc_num not in accounts:
            return acc_num

# Create Account
def create_account():
    accounts = load_accounts()
    name = input("Enter Full Name: ").strip()
    age = input("Enter Age: ").strip()
    email = input("Enter Email: ").strip()
    deposit = float(input("Enter Initial Deposit: "))

    acc_num = generate_account_number(accounts)

    accounts[acc_num] = {
        "Name": name,
        "Age": age,
        "Email": email,
        "Balance": deposit
    }

    save_accounts(accounts)
    print(f"\n✅ Account created successfully! Your Account Number is {acc_num}\n")

# Read Account
def read_account():
    accounts = load_accounts()
    search = input("Enter Account Number or Name: ").strip()

    # Search by account number
    if search in accounts:
        print("\n--- Account Details ---")
        for key, value in accounts[search].items():
            print(f"{key}: {value}")
        print(f"Account Number: {search}\n")
        return

    # Search by name
    found = False
    for acc_num, details in accounts.items():
        if details["Name"].lower() == search.lower():
            print("\n--- Account Details ---")
            for key, value in details.items():
                print(f"{key}: {value}")
            print(f"Account Number: {acc_num}\n")
            found = True
    if not found:
        print("❌ Account not found.\n")

# Update Account
def update_account():
    accounts = load_accounts()
    acc_num = input("Enter Account Number to update: ").strip()

    if acc_num not in accounts:
        print("❌ Account not found.\n")
        return

    print("\n--- Update Options ---")
    print("1. Update Email")
    print("2. Update Age")
    print("3. Deposit Money")
    choice = input("Choose an option: ").strip()

    if choice == "1":
        new_email = input("Enter new Email: ").strip()
        accounts[acc_num]["Email"] = new_email
    elif choice == "2":
        new_age = input("Enter new Age: ").strip()
        accounts[acc_num]["Age"] = new_age
    elif choice == "3":
        amount = float(input("Enter amount to deposit: "))
        accounts[acc_num]["Balance"] += amount
    else:
        print("❌ Invalid choice.")
        return

    save_accounts(accounts)
    print("✅ Account updated successfully!\n")

# Delete Account
def delete_account():
    accounts = load_accounts()
    acc_num = input("Enter Account Number to delete: ").strip()

    if acc_num in accounts:
        del accounts[acc_num]
        save_accounts(accounts)
        print("✅ Account deleted successfully!\n")
    else:
        print("❌ Account not found.\n")

# Main Menu
def main():
    while True:
        print("\n--- Banking System Menu ---")
        print("1. Create Account")
        print("2. Read Account")
        print("3. Update Account")
        print("4. Delete Account")
        print("5. Exit")
        choice = input("Enter your choice: ").strip()

        if choice == "1":
            create_account()
        elif choice == "2":
            read_account()
        elif choice == "3":
            update_account()
        eli
